import os
import httpx
import asyncio
from models.models import ProductResponse

STOCK_URL = os.getenv("STOCK_URL", "http://localhost:8001")
MOVEMENTS_URL = os.getenv("MOVEMENTS_URL", "http://localhost:8002")


async def fetch_stock(product_id: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{STOCK_URL}/stock/{product_id}", timeout=5.0)
        r.raise_for_status()
        return r.json()


async def fetch_movements(product_id: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{MOVEMENTS_URL}/movements/{product_id}", timeout=5.0)
        r.raise_for_status()
        return r.json()


async def get_product_full_info(product_id: str):
    """
    Ejecuta las dos llamadas en paralelo:
    - MS2 Stock
    - MS3 Movements
    """
    stock_task = fetch_stock(product_id)
    movements_task = fetch_movements(product_id)

    stock, movements = await asyncio.gather(stock_task, movements_task)

    return ProductResponse(
        product_id=product_id,
        stock=stock,
        movements=movements
    )
