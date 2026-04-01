from fastapi import FastAPI
from transformers import pipeline, set_seed
import uvicorn

app = FastAPI()

# 极其硬核：直接从集装箱内部的本地文件夹加载，0网络延迟！
generator = pipeline('text-generation', model='./local_model', device="cpu")

@app.post("/v1/chat/completions")
async def chat(request: dict):
    user_input = request["messages"][-1]["content"]
    set_seed(42)
    response = generator(user_input, max_length=50, num_return_sequences=1)
    
    return {
        "id": "chatcmpl-real-slm",
        "choices": [{
            "message": {
                "role": "assistant",
                "content": response[0]['generated_text']
            }
        }]
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
