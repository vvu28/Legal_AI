# server.py
from flask import Flask, request, jsonify
from flask_cors import CORS
from vectorstore import get_vectorstore

app = Flask(__name__)
CORS(app)  # allows your static HTML files to call this from a different origin/port

db = get_vectorstore()
retriever = db.as_retriever(search_kwargs={"k": 5})

@app.route("/api/query", methods=["POST"])
def query():
    data = request.get_json()
    query_text = data.get("query", "")
    if not query_text:
        return jsonify({"error": "No query provided"}), 400

    results = retriever.invoke(query_text)

    response = [
        {
            "content": doc.page_content,
            "metadata": doc.metadata,
        }
        for doc in results
    ]
    return jsonify({"results": response})

if __name__ == "__main__":
    app.run(port=5000, debug=True)