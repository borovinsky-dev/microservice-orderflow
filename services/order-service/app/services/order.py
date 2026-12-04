from app.repositories.order import OrderRepository
from app.schemas.order import OrderResponse, OrderCreate
from app.clients.catalog_client import CatalogClient
from app.models.order import Order
from app.models.order_item import OrderItem
from app.clients.payment_client import PaymentClient


class OrderService:
    def __init__(
        self,
        order_repo: OrderRepository,
        catalog_client: CatalogClient,
        payment_client: PaymentClient,
    ):
        self.repo = order_repo
        self.catalog_client = catalog_client
        self.payment_client = payment_client

    async def create(
        self,
        order_data: OrderCreate,
        user_id: str,
    ) -> OrderResponse:
        if not order_data.items:
            raise ValueError("An order must contain at least one item")

        order_items = []
        total_amount = 0

        for requested_item in order_data.items:
            if requested_item.quantity <= 0:
                raise ValueError("Item quantity must be greater than zero")

            catalog_item = await self.catalog_client.get_item(requested_item.product_id)

            order_items.append(
                OrderItem(
                    product_id=catalog_item.id,
                    product_name=catalog_item.name,
                    quantity=requested_item.quantity,
                    unit_price=catalog_item.price,
                )
            )
            total_amount += catalog_item.price * requested_item.quantity

        order = Order(
            user_id=user_id,
            status="created",
            total_amount=total_amount,
            items=order_items,
        )

        created_order = await self.repo.create(order)
        await self.repo.session.commit()

        await self.payment_client.create_payment(
            order_id=created_order.id,
            user_id=created_order.user_id,
            amount=created_order.total_amount,
        )

        return OrderResponse.model_validate(created_order)

    async def get(self, order_id: str, user_id: str) -> OrderResponse | None:
        order = await self.repo.get_by_id_and_user_id(order_id, user_id)
        if order is None:
            return None
        return OrderResponse.model_validate(order)
