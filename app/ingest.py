from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_huggingface import HuggingFaceEmbeddings
from vectorstore import get_vectorstore
from courtlistener import fetch_opinions

documents = fetch_opinions()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = splitter.split_documents(documents)

vectorstore = get_vectorstore()

vectorstore.add_documents(chunks)

print(f"Added {len(chunks)} chunks.")

"""

/workspaces/Legal_AI/app/embeddings.py:4: LangChainDeprecationWarning: The class `HuggingFaceBgeEmbeddings` 
was deprecated in LangChain 0.2.2 and will be removed in 1.0. An updated version of the class exists in the
`langchain-huggingface package and should be used instead. To use it run `pip install -U `langchain-huggingface`
and import as `from `langchain_huggingface import HuggingFaceEmbeddings``.

Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits 
and faster downloads.
Added 1565 chunks.

"""