from fastapi import FastAPI
from app.routers import auth, card
#Elena
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

# ---- Configuración de CORS ----
origins = [
    "http://localhost:5173"  # la URL de tu frontend
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # permite solo tu frontend
    allow_credentials=True,
    allow_methods=["*"],    # permite GET, POST, PUT, DELETE...
    allow_headers=["*"],
)

# -------------------------------

app.include_router(auth.router)
app.include_router(card.router)

@app.get("/")
def root():
    return {"message": "API funcionando"}