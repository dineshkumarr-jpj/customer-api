from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from src.routes import webhooks
from src.database import get_db
from src.routes import customers
app = FastAPI(title="Customer API")
app.include_router(customers.router)
app.include_router(webhooks.router)

@app.get("/health")
def health_check(db: Session = Depends(get_db)):
    return {
        "status": "healthy",
        "database": "connected"
    }