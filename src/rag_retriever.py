from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings


# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# Load vector database
db = FAISS.load_local(
    "vector_store",
    embeddings,
    allow_dangerous_deserialization=True
)


def retrieve_txt(query):

    docs = db.similarity_search(query, k=4)

    return docs