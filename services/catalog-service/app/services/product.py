from app.repositories.product import ProductRepository
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse


class ProductService:
    def __init__(self, repo: ProductRepository):
        self.repo = repo

    async def get_all(self) -> list[ProductResponse]:
        products = await self.repo.get_all()
        return [ProductResponse.model_validate(product) for product in products]

    async def get_by_id(self, product_id: str) -> ProductResponse | None:
        result = await self.repo.get_by_id(product_id)
        if result is None:
            return None
        return ProductResponse.model_validate(result)

    async def create(self, product: ProductCreate) -> ProductResponse:
        # в словарь
        product_dict = product.model_dump()
        # создание orm
        new_product = Product(**product_dict)
        await self.repo.create(new_product)
        await self.repo.session.commit()
        return ProductResponse.model_validate(new_product)

    async def delete(self, product_id: str) -> None:
        product = await self.repo.get_by_id(product_id)

        if product is None:
            return None

        await self.repo.delete(product)
        await self.repo.session.commit()

    async def update(
        self, product_id: str, product_update: ProductUpdate
    ) -> ProductResponse | None:
        product = await self.repo.get_by_id(product_id=product_id)
        if product is None:
            return None
        await self.repo.update(product, product_update.model_dump(exclude_unset=True))
        await self.repo.session.commit()
        return ProductResponse.model_validate(product)
