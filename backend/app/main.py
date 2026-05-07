# Backend API Application 
from fastapi import FastAPI 
from fastapi.middleware.cors import CORSMiddleware 
import logging 
from loguru import logger 
 
logger.add("logs/app.log", rotation="500 MB") 
 
app = FastAPI( 
    title="Smart IV Fluid System API", 
    description="Backend API for Smart Intravenous Fluid Monitoring System", 
    version="1.0.0", 
    docs_url="/api/docs", 
    redoc_url="/api/redoc" 
) 
 
app.add_middleware( 
    CORSMiddleware, 
    allow_origins=["http://localhost:5173", "http://localhost:3000"], 
    allow_credentials=True, 
    allow_methods=["*"], 
    allow_headers=["*"], 
) 
 
@app.get("/") 
async def root(): 
    return { 
        "message": "Smart IV Fluid System API", 
        "status": "running", 
        "version": "1.0.0" 
    } 
 
@app.get("/health") 
async def health_check(): 
    return {"status": "healthy"} 
 
if __name__ == "__main__": 
    import uvicorn 
    uvicorn.run( 
        "main:app", 
        host="0.0.0.0", 
        port=8000, 
        reload=True, 
        log_level="info" 
    ) 
