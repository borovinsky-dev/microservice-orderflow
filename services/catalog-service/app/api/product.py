from fastapi import APIRouter, status

from app.api.dependecies import ProductServiceDep

from app.schemas.product import ProductResponse, ProductCreate, ProductUpdate

router = APIRouter(prefix="/products", tags=["product"])


@router.get(
    "/all", response_model=list[ProductResponse], status_code=status.HTTP_200_OK
)
async def get_all(service: ProductServiceDep):
    return await service.get_all()


@router.get(
    "/get/{product_id}", response_model=ProductResponse, status_code=status.HTTP_200_OK
)
async def get_by_id(product_id: str, service: ProductServiceDep):
    return await service.get_by_id(product_id)


@router.post(
    "/create", response_model=ProductResponse, status_code=status.HTTP_201_CREATED
)
async def add(product_create: ProductCreate, service: ProductServiceDep):
    return await service.create(product_create)


@router.patch(
    "/update/{product_id}",
    response_model=ProductResponse,
    status_code=status.HTTP_200_OK,
)
async def update(
    product_id: str, product_update: ProductUpdate, service: ProductServiceDep
):
    return await service.update(product_id, product_update)


@router.delete(
    "/delete/{product_id}", response_model=None, status_code=status.HTTP_204_NO_CONTENT
)
async def delete(product_id: str, service: ProductServiceDep):
    await service.delete(product_id)
