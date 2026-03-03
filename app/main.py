from fastapi import FastAPI
from app.routes.auth import router as auth_router
from app.routes.users import router as users_router
from app.routes.clients import router as clients_router
app = FastAPI(title="Helpdesk API")

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(clients_router)

@app.get("/health")
def health():
    return {"status": "ok"}