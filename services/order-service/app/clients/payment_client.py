from typing import Any

import httpx


class PaymentClient:
    def __init__(self, base_url: str) -> None:
        self.base_url = base_url

    async def create_payment(
        self,
        *,
        order_id: str,
        user_id: str,
        amount: int,
    ) -> dict[str, Any]:
        payload = {
            "order_id": order_id,
            "user_id": user_id,
            "status": "pending",
            "amount": amount,
        }

        async with httpx.AsyncClient(base_url=self.base_url) as client:
            response = await client.post("/payments/create", json=payload)
            response.raise_for_status()
            return response.json()
