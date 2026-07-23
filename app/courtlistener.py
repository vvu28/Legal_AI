from langchain_core.documents import Document
from bs4 import BeautifulSoup
import requests
from dotenv import load_dotenv
import os

def fetch_opinions():
    load_dotenv()
    API_KEY = os.getenv("COURTLISTENER_API_KEY")
    headers = {"Authorization": f"Token {API_KEY}"}

    response = requests.get(
        "https://www.courtlistener.com/api/rest/v4/opinions/?format=json",
        headers=headers
    )
    response.raise_for_status()
    data = response.json()

    documents = []
    for opinion in data["results"]:
        raw_html = opinion["html_with_citations"]
        if not raw_html:
            continue

        # Strip HTML tags, keep visible text (citations render as plain text like "389 P.3d 476")
        clean_text = BeautifulSoup(raw_html, "html.parser").get_text(separator=" ", strip=True)

        documents.append(
            Document(
                page_content=clean_text,
                metadata={
                    "id": opinion["id"],
                    "url": f"https://www.courtlistener.com{opinion['absolute_url']}",
                    "cluster_id": opinion["cluster_id"],
                    "cluster": opinion["cluster"],
                    "author": opinion["author"],
                    "author_str": opinion["author_str"],
                    "type": opinion["type"],
                    "per_curiam": opinion["per_curiam"],
                    "absolute_url": opinion["absolute_url"],
                }
            )
        )
    return documents