from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from bot.orders import execute_order
import os

app = FastAPI()

API_KEY = "YOUR_TESTNET_API_KEY"
API_SECRET = "YOUR_TESTNET_API_SECRET"

class OrderRequest(BaseModel):
    symbol: str
    side: str
    order_type: str
    quantity: float
    price: float | None = None

@app.post("/api/order")
def place_order(req: OrderRequest):
    result = execute_order(
        API_KEY,
        API_SECRET,
        req.symbol,
        req.side,
        req.order_type,
        req.quantity,
        req.price,
    )
    return result

@app.get("/")
def serve_frontend():
    return FileResponse(os.path.join("web", "index.html"))
