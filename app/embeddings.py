from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
import os

def get_embeddings():
    load_dotenv()
    HF_TOKEN = os.getenv("HF_TOKEN")
    return HuggingFaceEmbeddings(
        model_name="BAAI/bge-small-en-v1.5",
        model_kwargs={
            "device": "cpu",
            "token": HF_TOKEN,
            },
        encode_kwargs={"normalize_embeddings": True},
    )