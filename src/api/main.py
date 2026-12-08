from fastapi import FastAPI, HTTPException, Depends, Security, Request
from fastapi.security import APIKeyHeader
from src.agent.operations_agent import OperationsAgent
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from src.rag.rag_assistant import RAGAssistant
from src.agent.business_tools import (
    predict_customer_churn,
    classify_support_ticket,
    analyze_business_document
)
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
import joblib
from config.settings import settings

limiter = Limiter(key_func=get_remote_address)
app = FastAPI(
    title="Enterprise AI Customer Intelligence & Operations Platform",
    description="API for customer analytics, ticket intelligence, document analysis, RAG and business operations.",
    version="1.0.0"
)
app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)

_operations_agent = None
_sentiment_model = None
_priority_model = None


api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)
def get_priority_model():
    global _priority_model

    if _priority_model is None:
        _priority_model = joblib.load(
            "models/ticket_priority_model.joblib"
        )

    return _priority_model

def get_sentiment_model():
    global _sentiment_model

    if _sentiment_model is None:
        _sentiment_model = joblib.load(
            "models/sentiment_model.joblib"
        )

    return _sentiment_model

def verify_api_key(api_key: str = Security(api_key_header)):
    if not settings.API_KEY:
        raise HTTPException(
            status_code=500,
            detail="API key is not configured."
        )

    if api_key != settings.API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API key."
        )

    return api_key

def get_operations_agent():
    global _operations_agent

    if _operations_agent is None:
        _operations_agent = OperationsAgent()

    return _operations_agent

class ChurnRequest(BaseModel):
    customer_id: str = Field(min_length=1)


class TicketRequest(BaseModel):
    message: str = Field(min_length=1)


class DocumentRequest(BaseModel):
    file_path: str = Field(min_length=1)

class RAGSearchRequest(BaseModel):
    question: str = Field(min_length=1)

class AgentRequest(BaseModel):
    message: str = Field(min_length=1)
    conversation_id: str = "default"

@app.post("/predict/priority")
@limiter.limit("10/minute")
def predict_ticket_priority(
    request: Request,
    ticket_request: TicketRequest,
    api_key: str = Depends(verify_api_key)):
    try:
        model = get_priority_model()
        priority = model.predict([ticket_request.message])[0]

        return {
            "message": ticket_request.message,
            "predicted_priority": priority
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Ticket priority prediction failed."
        )


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Enterprise AI Platform API is running."
    }


@app.post("/predict/churn")
@limiter.limit("10/minute")
def predict_churn(request: Request,churn_request: ChurnRequest,api_key: str = Depends(verify_api_key)):
    try:
        return predict_customer_churn(churn_request.customer_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))
    except FileNotFoundError as error:
        raise HTTPException(status_code=500, detail=str(error))


@app.post("/predict/ticket")
@limiter.limit("10/minute")
def predict_ticket(request:Request, ticket_request: TicketRequest,api_key: str = Depends(verify_api_key)):
    try:
        category = classify_support_ticket(ticket_request.message)
        return {
            "message": ticket_request.message,
            "predicted_category": category
        }
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except FileNotFoundError as error:
        raise HTTPException(status_code=500, detail=str(error))

@app.post("/predict/sentiment")
@limiter.limit("10/minute")
def predict_sentiment(
    request: Request,
    ticket_request: TicketRequest,
    api_key: str = Depends(verify_api_key)
):
    try:
        model = get_sentiment_model()
        sentiment = model.predict([ticket_request.message])[0]

        return {
            "message": ticket_request.message,
            "predicted_sentiment": sentiment
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Sentiment prediction failed."
        )

@app.post("/analyze/document")
@limiter.limit("10/minute")
def analyze_document(request:Request,document_request: DocumentRequest,api_key: str = Depends(verify_api_key)):
    try:
        return analyze_business_document(document_request.file_path)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except FileNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))

@app.post("/search")
@limiter.limit("10/minute")
def search_documents(request:Request,search_request: RAGSearchRequest,api_key: str = Depends(verify_api_key)):
    try:
        assistant = RAGAssistant()
        answer = assistant.ask(search_request.question)

        return {
            "question": search_request.question,
            "answer": answer
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception as error:
        print("RAG SEARCH ERROR:", repr(error))
        raise HTTPException(
            status_code=500,
            detail="RAG search failed."
        )
@app.post("/chat")
@limiter.limit("10/minute")
def chat_stream(request:Request,chat_request: RAGSearchRequest,api_key: str = Depends(verify_api_key)):
    try:
        assistant = RAGAssistant()

        return StreamingResponse(
            assistant.ask_stream(chat_request.question),
            media_type="text/plain"
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
@app.post("/agent/run")
@limiter.limit("10/minute")
def run_agent(request: Request,agent_request: AgentRequest,api_key: str = Depends(verify_api_key)):
    try:
        agent = get_operations_agent()

        answer = agent.run(
            agent_request.message,
            conversation_id=agent_request.conversation_id
        )

        pending_approvals = [
            {
                "action_id": action_id,
                "action_name": action["action_name"],
                "status": action["status"],
                "action_details": action["action_details"]
            }
            for action_id, action in agent.approval_manager.pending_actions.items()
            if action["status"] == "pending"
        ]

        return {
            "message": agent_request.message,
            "response": answer,
            "conversation_id": agent_request.conversation_id,
            "pending_approvals": pending_approvals
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Agent execution failed."
        )
@app.post("/agent/approve/{action_id}")
@limiter.limit("10/minute")
def approve_agent_action(request:Request,action_id: str,api_key: str = Depends(verify_api_key)):
    try:
        agent = get_operations_agent()
        result = agent.approve_and_execute(action_id)

        return {
            "status": "approved_and_executed",
            "action_id": action_id,
            "result": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Approval execution failed."
        )
@app.post("/agent/reject/{action_id}")
@limiter.limit("10/minute")
def reject_agent_action(
    request: Request,
    action_id: str,
    api_key: str = Depends(verify_api_key)
):
    try:
        agent = get_operations_agent()
        result = agent.reject_pending_action(action_id)

        return {
            "status": "rejected",
            "action_id": action_id,
            "result": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Action rejection failed."
        )