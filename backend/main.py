from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import settings
from pydantic import BaseModel
from twilio.rest import Client
from openai import OpenAI

# Initialize the OpenAI client
openai_client = OpenAI(api_key=settings.openai_api_key)

app = FastAPI(
    title="Telugu AI Voice Assistant",
    description="Backend for the Telugu AI Voice Assistant system.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "app": "Telugu AI Voice Assistant",
        "environment": "development"
    }

from typing import Optional

class ChatRequest(BaseModel):
    chatInput: Optional[str] = ""
    sessionId: Optional[str] = ""
    action: Optional[str] = ""
    phoneNumber: Optional[str] = ""

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    if request.action == "loadHistory":
        return [] # Return empty array for history
        
    user_message = request.chatInput.lower()
    
    # If the user asks for a call in the chat, trigger it!
    if "call" in user_message:
        try:
            client = Client(settings.twilio_account_sid, settings.twilio_auth_token)
            target_number = request.phoneNumber if request.phoneNumber else '+916301576935'
            
            execution = client.studio.v2.flows('FW3ab7daa98595a4bd022cc6d744889a4d').executions.create(
                to=target_number,
                from_=settings.twilio_phone_number,
                parameters={
                    'text': "Hello! You requested a call from the chat interface."
                }
            )
            return {
                "output": f"I am calling you right now! (Execution SID: {execution.sid})"
            }
        except Exception as e:
            return {
                "output": f"I tried to call you, but encountered an error: {str(e)}"
            }

    # Generate real AI response using OpenAI LLM
    try:
        response = openai_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful and intelligent Telugu AI assistant. You can converse naturally in English and Telugu (using Telugu script when appropriate). You are concise, friendly, and helpful. Do not mention that you are an AI developed by OpenAI."},
                {"role": "user", "content": request.chatInput}
            ]
        )
        ai_response = response.choices[0].message.content
        return {
            "output": ai_response
        }
    except Exception as e:
        return {
            "output": f"I'm sorry, my AI brain is experiencing a temporary error: {str(e)}"
        }

@app.post("/make_call")
async def make_call_endpoint(request: ChatRequest):
    # Use provided text or fallback
    text_to_say = request.chatInput if request.chatInput else "Hello! I am your AI assistant."
    
    # Use provided phone number or fallback to the default one
    target_number = request.phoneNumber if request.phoneNumber else '+916301576935'
    
    try:
        client = Client(settings.twilio_account_sid, settings.twilio_auth_token)
        execution = client.studio.v2.flows('FW3ab7daa98595a4bd022cc6d744889a4d').executions.create(
            to=target_number,
            from_=settings.twilio_phone_number,
            parameters={
                'text': text_to_say
            }
        )
        return {"status": "success", "execution_sid": execution.sid, "ai_text": text_to_say}
    except Exception as e:
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    # Added to trigger hot reload for new env vars
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
