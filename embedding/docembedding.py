from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding= OpenAIEmbeddings(model='text-embedding-3-large', dimensions=32)

documents = [
    "The cat is on the table.",
    "The dog is in the garden.",
    "The bird is flying in the sky."
]
result=embedding.embed_documents(documents)


print(str(result))
