from pydantic import BaseModel
from typing import List
from fastapi import FastAPI
from ai_agent import get_response_from_ai_agent
import uvicorn

class RequestState(BaseModel):
    model_name: str
    model_provider: str
    system_prompt: str
    messages: List[str]
    allow_search: bool

ALLOWED_MODEL_NAMES = [
    "llama3-70b-8192",
    "mixtral-8x7b-32768",
    "llama-3.3-70b-versatile",
    "gpt-4o-mini"
]

app = FastAPI(title="LangGraph AI Agent")

@app.post("/chat")
async def chat_endpoint(request: RequestState):
    """
    API Endpoint to interact with the Chatbot using LangGraph and search tools.
    It dynamically selects the model specified in the request.
    """
    if request.model_name not in ALLOWED_MODEL_NAMES:
        return {"error": "Invalid model name. Kindly select a valid AI model."}

    valid_providers = ["Groq", "OpenAI"]
    provider = request.model_provider
    if provider not in valid_providers:
        raise ValueError(f"Provider must be one of {valid_providers}. You sent '{provider}'")

    # Prepare arguments
    llm_id = request.model_name
    query = request.messages[-1] if request.messages else ""
    allow_search = request.allow_search
    system_prompt = request.system_prompt

    # Get response from AI agent
    response = get_response_from_ai_agent(
        llm_id, query, allow_search, system_prompt, provider
    )
    return {"response": response}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=9990)
    
    ''''{
  "model_name": "llama-3.3-70b-versatile",
  "model_provider": "Groq",
  "system_prompt": "act as good AI agent",
  "messages": [
    "what is capital of india"
  ],
  "allow_search": true
}'''

'''# step 1: Setup Pydantic Model (Schema Validation)
from pydantic import BaseModel
from typing import List
from fastapi import FastAPI
from ai_agent import get_response_from_ai_agent
import uvicorn
class RequestState(BaseModel):
    model_name: str
    model_provider: str
    system_propt: str  # assuming this is a system prompt
    messages: List[str]
    allow_search: bool
ALLOWED_MODEL_NAMES=["llama3-70b-8192", "mixtral-8x7b-32768", "llama-3.3-70b-versatile", "gpt-4o-mini"]

# step 2: Setup AI Agent from Frontend Request
app = FastAPI(title="LangGraph AI Agent")

@app.post("/chat")
def chat_endpoint(request: RequestState):
    """
    API Endpoint to interact with the Chatbot using LangGraph and search tools. 
    It dynamically selects the model specified in the request
    """
    def chat_endpoint():
        return {"message": "Hello from chat endpoint!"}
    if request.model_name not in ALLOWED_MODEL_NAMES:
        return {"error": "Invalid model name. Kindly select a valid AI model"}
    #create Ai agent and get  respones prompt
    llm_id=request.model_name
    query=request.messages
    allow_search=request.allow_search
    system_prompt=request.system_propt
    provider=request.model_provider
    
    respones=get_response_from_ai_agent(llm_id,query,allow_search,system_prompt,provider)
    return respones

# step 3: Run and explore Swagger UI docs
if __name__ == "__main__":
    
    uvicorn.run(app, host="127.0.0.1", port=9990)
    
# Run the server using: uvicorn main:app --reload
'''