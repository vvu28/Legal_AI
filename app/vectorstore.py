from langchain_chroma import Chroma
from embeddings import get_embeddings

DB_PATH = "./data/chroma"

def get_vectorstore():
    return Chroma(
        persist_directory=DB_PATH,
        embedding_function=get_embeddings()
    )