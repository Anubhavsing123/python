# Exercise 34: Order Status with Enum

from enum import Enum


class OrderStatus(Enum):
    PENDING = 1
    SHIPPED = 2
    DELIVERED = 3


class Order:
    def __init__(self, order_id):
        self.order_id = order_id
        self.status = OrderStatus.PENDING

    def advance(self):
        members = list(OrderStatus)
        index = members.index(self.status)
        if index == len(members) - 1:
            raise ValueError(f"order {self.order_id} is already delivered")
        self.status = members[index + 1]


order = Order(101)
print(order.status.name)
for _ in range(3):
    try:
        order.advance()
        print(order.status.name)
    except ValueError as e:
        print("Error:", e)
print(order.status is OrderStatus.DELIVERED)