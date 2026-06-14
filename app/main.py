from fastapi import FastAPI
from app.routes.webhook import router as webhook_router
from app.routes.dashboard import router as dashboard_router

app = FastAPI()

app.include_router(webhook_router)
app.include_router(dashboard_router)

@app.get("/")
def home():
    return {"msg": "AI CRM Running"}