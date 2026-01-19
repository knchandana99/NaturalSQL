from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.services.query_service import QueryService
from app.infra.db import init_db

app = FastAPI(title="Modular Text-to-SQL API")
service = QueryService()

init_db()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       
    allow_credentials=True,
    allow_methods=["*"],        
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    text: str

@app.get("/")
def root():
    return {
        "status": "ok",
        "message": "Text-to-SQL API is running"
    }

@app.on_event("startup")
def startup():
    init_db()


@app.post("/query")
def query(req: QueryRequest):
    result = service.handle(req.text)
    print("BACKEND RESPONSE:", result)

    return {
        "sql_query": result.get("sql"),
        "results": result.get("data", []),
        "row_count": result.get("count", [])
    }



@app.get("/health")
def health():
    return {"status": "ok"}

