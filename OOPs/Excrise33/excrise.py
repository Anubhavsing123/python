# Exercise 33: Abstract PaymentMethod Base Class

from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        ...


class CreditCard(PaymentMethod):
    def __init__(self, last4):
        self.last4 = last4

    def pay(self, amount):
        return f"Charged {amount} to card ending {self.last4}"


class PayPal(PaymentMethod):
    def __init__(self, email):
        self.email = email

    def pay(self, amount):
        return f"Sent {amount} via PayPal account {self.email}"


class GiftCard(PaymentMethod):      # forgot to implement pay()
    pass


for method in [CreditCard("1234"), PayPal("emma@example.com")]:
    print(method.pay(50))

try:
    GiftCard()
except TypeError:
    print("GiftCard can't be created: pay() is not implemented")