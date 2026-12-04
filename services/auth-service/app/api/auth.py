from fastapi import APIRouter, status

from app.api.dependencies import AsyncServiceDep
from app.schemas.user import UserResponse, UserRegister, UserLogin, UserTokenResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
async def register(
    user_data: UserRegister,
    service: AsyncServiceDep,
):
    return await service.register(user_data)


@router.post(
    "/login",
    response_model=UserTokenResponse,
    status_code=status.HTTP_200_OK,
)
async def login(
    user_data: UserLogin,
    service: AsyncServiceDep,
):
    return await service.login(user_data)
