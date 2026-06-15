from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

import numpy as np
import sklearn.metrics.pairwise as pairwise
load_dotenv()

embedding= HuggingFaceEmbeddings(model="sentence-transformers/all-MiniLM-L6-v2" )

documents = [
    "Mohammad Babar Azam, born 15 October 1994 in Lahore, is a Pakistani international cricketer and former captain of the national team in all formats.",
    "Shahid Afridi, born 1 March 1980 in Khyber Agency, is a Pakistani former cricketer and captain of the national team in all formats.",
    "Shoaib Akhtar, born 13 August 1975 in Rawalpindi, is a Pakistani former cricketer and fast bowler.",
    "Younis Khan, born 27 November 1977 in Karachi, is a Pakistani former cricketer and captain of the national team in all formats."

   

   
]
query = "Younuis khan born date ?"


doc_embeddings = embedding.embed_documents(documents)
query_embedding = embedding.embed_query(query)

similarities = pairwise.cosine_similarity([query_embedding], doc_embeddings)[0]


index ,score=sorted(enumerate(similarities), key=lambda x: x[1],)[-1]

print(f"Query: {query}")

print(f"Most similar document: {documents[index]} with a similarity score of {score}")


