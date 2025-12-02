from fastapi import APIRouter
from logic.orchestrator_logic import get_product_full_info
from models.models import ProductResponse

router = APIRouter()
ENDPOINT_NAME = "/orchestrator"


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product_info(product_id: str):
    """
    Endpoint principal del Orquestador.
    """
    return await get_product_full_info(product_id)
