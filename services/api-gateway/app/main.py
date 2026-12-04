from fastapi import FastAPI, APIRouter

from app.routers import auth, catalog, orders

app = FastAPI(title="API Gateway")

router = APIRouter(prefix="/api")

router.include_router(auth.router)
router.include_router(catalog.router)
router.include_router(orders.router)

app.include_router(router)
