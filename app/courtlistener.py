# courtlistener.py
from langchain_core.documents import Document
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import requests
import time
import json
import os
from collections import deque
from datetime import datetime, timezone

STATE_FILE = "ingest_state.json"

# Rate limits (2x boosted through Aug 6, 2026 — revert to base limits after that)
MAX_PER_MINUTE = 10
MAX_PER_HOUR = 100
MAX_PER_DAY = 250
SAFETY_MARGIN = 5  # stop a few requests early to avoid edge-case overshoot


class RateLimiter:
    """Tracks request timestamps and sleeps/stops as needed to respect
    per-minute, per-hour, and per-day limits."""

    def __init__(self):
        self.minute_times = deque()
        self.hour_times = deque()
        self.day_count = 0
        self.day_date = datetime.now(timezone.utc).date()
        self._load_day_count()

    def _load_day_count(self):
        if os.path.exists(STATE_FILE):
            with open(STATE_FILE) as f:
                state = json.load(f)
            saved_date = state.get("date")
            if saved_date == str(self.day_date):
                self.day_count = state.get("requests_today", 0)

    def _prune(self, dq, window_seconds):
        now = time.time()
        while dq and now - dq[0] > window_seconds:
            dq.popleft()

    def can_make_request(self):
        today = datetime.now(timezone.utc).date()
        if today != self.day_date:
            # new day, reset daily counter
            self.day_date = today
            self.day_count = 0

        if self.day_count >= MAX_PER_DAY - SAFETY_MARGIN:
            return False
        return True

    def wait_if_needed(self):
        self._prune(self.minute_times, 60)
        self._prune(self.hour_times, 3600)

        if len(self.minute_times) >= MAX_PER_MINUTE:
            sleep_time = 60 - (time.time() - self.minute_times[0]) + 0.5
            if sleep_time > 0:
                time.sleep(sleep_time)
            self._prune(self.minute_times, 60)

        if len(self.hour_times) >= MAX_PER_HOUR:
            sleep_time = 3600 - (time.time() - self.hour_times[0]) + 0.5
            if sleep_time > 0:
                time.sleep(sleep_time)
            self._prune(self.hour_times, 3600)

    def record_request(self):
        now = time.time()
        self.minute_times.append(now)
        self.hour_times.append(now)
        self.day_count += 1


def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE) as f:
            return json.load(f)
    return {"next_url": None, "requests_today": 0, "date": None}


def save_state(next_url, limiter):
    state = {
        "next_url": next_url,
        "requests_today": limiter.day_count,
        "date": str(limiter.day_date),
    }
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)


_court_cache = {}


def get(url, headers, limiter):
    """A rate-limited GET request. Returns None if the daily budget is used up."""
    if not limiter.can_make_request():
        return None
    limiter.wait_if_needed()
    resp = requests.get(url, headers=headers)
    limiter.record_request()
    resp.raise_for_status()
    return resp


def fetch_court_name(court_url, headers, limiter):
    if court_url in _court_cache:
        return _court_cache[court_url]
    resp = get(court_url, headers, limiter)
    if resp is None:
        return "Unknown Court"
    name = resp.json().get("full_name", "Unknown Court")
    _court_cache[court_url] = name
    return name


def fetch_cluster_data(cluster_url, headers, limiter):
    resp = get(cluster_url, headers, limiter)
    if resp is None:
        return None
    data = resp.json()
    court_name = (
        fetch_court_name(data["court"], headers, limiter)
        if data.get("court")
        else "Unknown Court"
    )
    return {
        "case_name": data.get("case_name", "Untitled Case"),
        "date_filed": data.get("date_filed", ""),
        "court_name": court_name,
    }


def fetch_opinions(query=None, max_new_documents=200):
    load_dotenv()
    API_KEY = os.getenv("COURTLISTENER_API_KEY")
    headers = {"Authorization": f"Token {API_KEY}"}

    limiter = RateLimiter()
    state = load_state()

    # type=o restricts search to case law opinions (as opposed to PACER filings, judges, oral args)
    base_url = "https://www.courtlistener.com/api/rest/v4/search/?type=o"
    if query:
        base_url += f"&q={requests.utils.quote(query)}"

    url = state.get("next_url") or base_url
    documents = []

    while url and len(documents) < max_new_documents:
        if not limiter.can_make_request():
            print("Daily rate limit reached. Stopping early — progress saved.")
            save_state(url, limiter)
            return documents

        resp = get(url, headers, limiter)
        if resp is None:
            save_state(url, limiter)
            return documents

        data = resp.json()

        for result in data["results"]:
            if len(documents) >= max_new_documents:
                break
            if not limiter.can_make_request():
                print("Daily rate limit reached mid-page. Stopping early — progress saved.")
                save_state(url, limiter)
                return documents

            # search results don't include full text — fetch the opinion itself
            opinion_id = result["id"]
            opinion_resp = get(
                f"https://www.courtlistener.com/api/rest/v4/opinions/{opinion_id}/?format=json",
                headers, limiter
            )
            if opinion_resp is None:
                save_state(url, limiter)
                return documents
            opinion = opinion_resp.json()

            text = opinion.get("html_with_citations")
            if not text:
                continue

            cluster_info = fetch_cluster_data(opinion["cluster"], headers, limiter)
            if cluster_info is None:
                save_state(url, limiter)
                return documents

            clean_text = BeautifulSoup(text, "html.parser").get_text(separator=" ", strip=True)

            documents.append(
                Document(
                    page_content=clean_text,
                    metadata={
                        "id": opinion["id"],
                        "url": f"https://www.courtlistener.com{opinion['absolute_url']}",
                        "cluster_id": opinion["cluster_id"],
                        "case_name": cluster_info["case_name"],
                        "date_filed": cluster_info["date_filed"],
                        "court_name": cluster_info["court_name"],
                        "author_str": opinion["author_str"],
                        "type": opinion["type"],
                        "per_curiam": opinion["per_curiam"],
                        "absolute_url": opinion["absolute_url"],
                    }
                )
            )

        url = data.get("next")

    save_state(url, limiter)
    print(f"Fetched {len(documents)} opinions this run. Requests used today: {limiter.day_count}")
    return documents