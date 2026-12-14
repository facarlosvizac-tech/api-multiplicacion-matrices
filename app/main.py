from fastapi import FastAPI
from .database import Base, engine
from .routers import auth, matrices

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de multiplicación de matrices",
    description="API REST con FastAPI, JWT y base de datos PostgreSQL.",
    version="1.0.0",
)

app.include_router(auth.router)
app.include_router(matrices.router)

@app.get("/")
def root():
    return {"mensaje": "API activa", "documentacion": "/docs"}

@app.get("/health")
def health():
    return {"status": "ok"}
