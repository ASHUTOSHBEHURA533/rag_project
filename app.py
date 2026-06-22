from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

loader = PyPDFLoader(r"C:\Users\behur\Downloads\MS-Dhoni-Biography.docx.pdf")

documents = loader.load()
print("Pages Loaded:", len(documents))

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(documents)
print("Chunks Created:", len(chunks))

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector = embeddings.embed_query("Who is MS Dhoni?")
print("Embedding Length:", len(vector))

db = FAISS.from_documents(
    chunks,
    embeddings
)

print("Vector Database Created Successfully")
print("Reached embeddings section")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Embeddings model loaded")

vector = embeddings.embed_query("Who is MS Dhoni?")

print("Embedding Length:", len(vector))
question = input("\nAsk a Question: ")

results = db.similarity_search(question, k=3)

print("\nRetrieved Chunks:\n")

for i, doc in enumerate(results, start=1):
    print(f"\nResult {i}")
    print(doc.page_content)
    print("-" * 50)