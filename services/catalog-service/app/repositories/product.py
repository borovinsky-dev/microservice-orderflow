from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.product import Product


class ProductRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, product_id: str) -> Product | None:
        return await self.session.get(Product, product_id)

    async def create(self, product: Product) -> Product:
        self.session.add(product)
        await self.session.flush()
        return product

    async def get_all(
        self,
    ) -> list[Product] | None:
        query_in_db = select(Product)
        products = await self.session.execute(query_in_db)
        return products.scalars().all()

    # в сервисе получаешь продукт по id и передаешь те значения которые хочешь изменить в виде словаря, через Pydantic-схему
    async def update(self, product: Product, data_update: dict) -> Product | None:
        for key, value in data_update.items():
            setattr(product, key, value)

        await self.session.flush()
        return product

    async def delete(self, product: Product) -> None:
        await self.session.delete(product)
