from fastapi import FastAPI
from app.routers import customers, purchases
from app.models import Base
from app.database import engine
from fastapi.middleware.cors import CORSMiddleware
from fastapi_pagination import add_pagination

app = FastAPI()
app.include_router(customers.router)
app.include_router(purchases.router)

Base.metadata.create_all(bind=engine)

add_pagination(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)