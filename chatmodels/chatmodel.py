from langchain_openai import ChatOpenAI

from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model="gpt-4o",temperature=0.9)

model.invoke("What is the capital of Pakistan ?")

print(model.content)