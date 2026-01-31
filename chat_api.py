from fastapi import FastAPI, Request
from pydantic import BaseModel
from src.utils.get_logger import Logger
from src.utils.agent import Agent

logger = Logger("chat_api_logger")
agent = Agent()

app = FastAPI()

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    status: str 
    response: str
    
class EmailRequest(BaseModel):
    email: str

class EmailResponse(BaseModel):
    status: str 
    response: str

@app.post("/query", response_model=QueryResponse)
async def chat_endpoint(request: QueryRequest):
    try:
        # Dummy response logic, replace with your chatbot logic
        logger.info(f"Received query: {request.query}")
        
        bot_response = agent.agent_query(request.query)
        logger.info(f"Responding with: {bot_response}")
        return QueryResponse(status="success", response=bot_response)
    except Exception as e:
        logger.error(f"Error processing query: {e}")
        return QueryResponse(status="error", response="Sorry, something went wrong.")
    
@app.post("/email", response_model=QueryResponse)
async def email_endpoint(request: EmailRequest):
    try:
        # Dummy response logic, replace with your chatbot logic
        logger.info(f"Received email query: {request.email}")
        
        bot_response = agent.agent_query(request.email)
        logger.info(f"Responding with: {bot_response}")
        return EmailResponse(status="success", response=bot_response)
    except Exception as e:
        logger.error(f"Error processing email query: {e}")
        return EmailResponse(status="error", response="Sorry, something went wrong.")