import os
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

hf_token = os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")

llm = HuggingFaceEndpoint(
    repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0:featherless-ai",
    task="text-generation",
    huggingfacehub_api_token=hf_token,   # explicitly pass token
)

model = ChatHuggingFace(llm=llm, temperature=0.9)
result = model.invoke("What is the capital of Pakistan?")
print(result.content)
