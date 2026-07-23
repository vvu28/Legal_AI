from vectorstore import get_vectorstore
db = get_vectorstore()

retriever = db.as_retriever(search_kwargs={"k":5})

results = retriever.invoke(     # This matches query to closes for for me!! returns k chunks
    "Tax law cases involving art"
)

for doc in results:
    print(doc.page_content)
