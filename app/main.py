from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import users, products

app = FastAPI(
    title="Learning Python",
    version="0.1.0",
    description="Phase 1: fundamentals with in-memory storage."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=True,
    allow_methods=["*"], allow_headers=["*"],
)

@app.get("/", tags=["Health"])
def root():
    return {"status": "ok"}

app.include_router(users.router)
app.include_router(products.router)
