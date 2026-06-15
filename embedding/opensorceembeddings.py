from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model="sentence-transformers/all-MiniLM-L6-v2")

documents = [
    "The cat is on the table.",
    "The dog is in the garden.",
    "The bird is flying in the sky."
]

vecter = embedding.embed_documents(documents)

print(str(vecter))