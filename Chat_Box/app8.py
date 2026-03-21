from fastapi import FastAPI  # pip install fastapi uvicorn pydantic google-generativeai
from pydantic import BaseModel
import google.generativeai as genai

app = FastAPI()

genai.configure(api_key="AIzaSyDpPLKj183WVJzqt_7Dhft-HTL_8SUvwaU")  # generate API key - https://ai.google.dev/gemini-api/docs/api-key

model = genai.GenerativeModel("gemini-2.5-flash")

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat(req: ChatRequest):
    try:
        response = model.generate_content(req.message)
        return {"reply": response.text}
    except Exception as e:
        return {"reply": "Gemini error occured",
            "error": str(e)}
    
# run this command in terminal - uvicorn app8:app --reload
# open in browser - http://127.0.0.1:8000/docs
