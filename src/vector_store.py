from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


def build_vector_store(documents):

    print("Splitting documents...")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)

    print("Total chunks created:", len(chunks))

    print("Loading embedding model...")

    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    print("Creating FAISS vector database...")

    vector_db = FAISS.from_documents(chunks, embeddings)

    vector_db.save_local("vector_store")

    print("Vector store saved successfully!")

    return vector_db