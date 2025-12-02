from fastapi import APIRouter
from views import orchestrator_view

router = APIRouter()
API_PREFIX = "/api"

router.include_router(orchestrator_view.router, prefix=orchestrator_view.ENDPOINT_NAME)
