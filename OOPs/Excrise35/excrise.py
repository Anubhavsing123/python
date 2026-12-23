# Exercise 35: Money Class with Equality and Hashing


class Money:
    def __init__(self,amount,currency):
        self.amount=amount
        self.currency=currency
    def __eq__(self, obj):
        if not isinstance(obj, Money):
            return NotImplemented
        return (self.amount,self.currency)==(obj.amount,obj.currency)

    def __hash__(self):
        return hash((self.amount,self.currency))
    def __repr__(self):
        return f"Money({self.amount}, {self.currency!r})"
a = Money(10, "USD")
b = Money(10, "USD")
c = Money(10, "EUR")

print(a == b, a is b, a == c)
print(len({a, b, c}))
prices = {a: "ten dollars"}
print(prices[b])
