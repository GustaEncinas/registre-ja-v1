from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Importar o router de auth
from app.api.v1.endpoints import auth 

app = FastAPI(title="Registre Já API", version="0.1.0")

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "*" # Em dev, libera geral
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/v1/auth", tags=["Autenticação"])

@app.get("/")
def read_root():
    return {"message": "Sistema Registre Já - API Online 🚀"}