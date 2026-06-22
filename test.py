from langchain_community.embeddings import HuggingFaceEmbeddings

print("Step 1")
print("Step 2")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    cache_folder="./models"
)

print("Step 3")

vector = embeddings.embed_query("Hello")

print("Step 4")
print("Embedding Length:", len(vector))
