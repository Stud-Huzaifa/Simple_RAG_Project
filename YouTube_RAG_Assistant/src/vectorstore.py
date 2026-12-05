from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


def create_vectorstore(chunks):

    # Load embedding model
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Store chunks and their embeddings in ChromaDB
    vectorstore = Chroma.from_texts(
        texts=chunks,
        embedding=embeddings,
        persist_directory="./chroma_db"
    )

    return vectorstore


