# Exercise 32: Product Dataclass with Defaults and Sortin

from dataclasses import dataclass,field

@dataclass(order=True)
class Product:
     price: float
     name: str = field(compare=False)
     tags: list = field(default_factory=list, compare=False)
laptop = Product(999.0, "Laptop")
mouse = Product(25.5, "Mouse")
monitor = Product(199.99, "Monitor")


mouse.tags.append("accessory")

for p in sorted([laptop, mouse, monitor]):
    print(p)
print("laptop tags:", laptop.tags)
 