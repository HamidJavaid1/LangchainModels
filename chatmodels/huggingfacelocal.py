import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
    pipeline_kwargs={
        "max_new_tokens": 100,
        "temperature": 0.9,
        "do_sample": True,
    }
)

model = ChatHuggingFace(llm=llm)

response = model.invoke("What is the capital of Pakistan?")

print(response.content)