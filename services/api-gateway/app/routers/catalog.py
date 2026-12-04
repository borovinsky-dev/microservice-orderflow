from fastapi import APIRouter, status

from app.api_client import request_service
from app.config import settings
from app.schemas import ProductResponse, ProductCreate, ProductUpdate

router = APIRouter(prefix="/products", tags=["product"])


@router.get(
    "/all",
    response_model=list[ProductResponse],
    status_code=status.HTTP_200_OK,
)
async def get_products():
    return await request_service(
        method="GET",
        url=f"{settings.catalog_service_url}/products/all",
    )


@router.get(
    "/get/{product_id}",
    response_model=ProductResponse,
    status_code=status.HTTP_200_OK,
)
async def get_product(product_id: str):
    return await request_service(
        method="GET",
        url=f"{settings.catalog_service_url}/products/get/{product_id}",
    )


@router.post(
    "/create",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_product(payload: ProductCreate):
    return await request_service(
        method="POST",
        url=f"{settings.catalog_service_url}/products/create",
        json_body=payload.model_dump(mode="json"),
    )


@router.patch(
    "/update/{product_id}",
    response_model=ProductResponse,
    status_code=status.HTTP_200_OK,
)
async def update_product(product_id: str, payload: ProductUpdate):
    return await request_service(
        method="PATCH",
        url=f"{settings.catalog_service_url}/products/update/{product_id}",
        json_body=payload.model_dump(mode="json"),
    )


@router.delete(
    "/delete/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_product(product_id: str):
    await request_service(
        method="DELETE",
        url=f"{settings.catalog_service_url}/products/delete/{product_id}",
    )
