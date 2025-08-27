#uvicorn main:app --reload
from fastapi import FastAPI

app = FastAPI()

from auth_routs import auth_router
from order_routs import order_router

app.include_router(auth_router)
app.include_router(order_router)