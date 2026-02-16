import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma



DB_DIR = "vector_db"
PROFILE_FILE = r"C:\Users\PRABU\Valantie_match\profiles.txt"

def ingest_profiles():
    embeddings = OpenAIEmbeddings()

    if not os.path.exists(PROFILE_FILE):
        raise FileNotFoundError(f"{PROFILE_FILE} not found!")

    with open(PROFILE_FILE, "r", encoding="utf-8") as f:
        text = f.read().strip()

    if not text:
        raise ValueError("profiles.txt is empty!")

    splitter = RecursiveCharacterTextSplitter(
        separator="\n\n",  # Split by double newlines for each profile
        chunk_size=100,
        chunk_overlap=15
    )
    chunks = splitter.split_text(text)

    if not chunks:
        raise ValueError("No text found to embed!")

    db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=DB_DIR
    )

    return len(chunks)
