from langchain_text_splitters import RecursiveCharacterTextSplitter
from vectorstore import get_vectorstore
from courtlistener import fetch_opinions

documents = fetch_opinions(query="tax law", max_new_documents=200)

splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
chunks = splitter.split_documents(documents)

vectorstore = get_vectorstore()
chunk_ids = [f"{chunk.metadata['id']}-{i}" for i, chunk in enumerate(chunks)]
vectorstore.add_documents(chunks, ids=chunk_ids)

print(f"Added {len(chunks)} chunks.")