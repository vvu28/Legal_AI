from vectorstore import get_vectorstore
db = get_vectorstore()

retriever = db.as_retriever(search_kwargs={"k":5})

results = retriever.invoke(     # This matches query to closest neighbor for me!! returns k chunks
    "What are the termination clauses?"
)

for doc in results:
    print(doc.page_content)
