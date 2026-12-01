from pydantic import BaseModel, ConfigDict


class ProductCreate(BaseModel):

    name: str
    description: str
    price: int
    image: str
    category: str


class ProductUpdate(BaseModel):

    name: str | None = None
    description: str | None = None
    price: int | None = None
    image: str | None = None
    category: str | None = None


class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    name: str
    description: str
    price: int
    image: str
    category: str
