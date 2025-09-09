from fastapi import FastAPI
from app.routers.sales import sales_router
app = FastAPI()

app.include_router(sales_router)
