from langchain_core.documents import Document
import requests
from dotenv import load_dotenv
import os

def fetch_opinions(): 
    # authorize api access
    load_dotenv()
    API_KEY = os.getenv("COURTLISTENER_API_KEY")
    headers = {
        "Authorization": f"Token {API_KEY}"
    }

    # load data
    response = requests.get(
        "https://www.courtlistener.com/api/rest/v4/opinions/?format=json",
        headers=headers
    )
    response.raise_for_status() # check for errors
    data = response.json()

    # store opinions in a list of documents
    documents=[]
    for opinion in data["results"]:
        text = opinion["html_with_citations"] 
        if not text:
            continue
        documents.append(
            Document(
                page_content=text,
                metadata={  # later implement cluster/docket/court to expand metadata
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