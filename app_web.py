import os
import streamlit as st
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

st.title("PDF Question Answering System")

loader = PyPDFLoader(r"C:\Users\behur\Downloads\MS-Dhoni-Biography.docx.pdf")
documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(documents)

# Disable symlink warning on Windows
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    cache_folder="./models"
)

db = FAISS.from_documents(chunks, embeddings)

question = st.text_input("Ask a Question")

if question:
    results = db.similarity_search(question, k=3)

    st.subheader("Retrieved Information")

    for doc in results:
        st.write(doc.page_content)