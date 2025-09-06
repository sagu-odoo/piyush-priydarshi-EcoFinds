from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import auth, products


Base.metadata.create_all(bind=engine)

app = FastAPI(title="EcoFinds API")


origins = [
    "http://localhost:5173/",
    # Add your production frontend URL here when deployed
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=[""],
    allow_headers=[""],
)


app.include_router(auth.router)
app.include_router(products.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to EcoFinds API"}

