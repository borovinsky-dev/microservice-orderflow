import httpx
from app.schemas.item import ItemFromCatalog


class CatalogClient:
    def __init__(self, base_url: str) -> None:
        self.base_url = base_url

    async def get_item(self, product_id: str) -> ItemFromCatalog:
        async with httpx.AsyncClient(base_url=self.base_url) as client:
            response = await client.get(f"/products/get/{product_id}")
            response.raise_for_status()
            return ItemFromCatalog.model_validate(response.json())
