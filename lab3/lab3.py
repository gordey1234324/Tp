from abc import*
from dataclasses import*
from typing import*

class OrderQueue:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.orders = []
        return cls._instance

    def add(self, order: str) -> None:
        self.orders.append(order)

class Delivery(ABC):
    @abstractmethod
    def instruction(self) -> str:
        pass

class Pickup(Delivery):
    def instruction(self) -> str:
        return "заберите заказ (касса)"

class Courier(Delivery):
    def instruction(self) -> str:
        return "ожидайте курьера"

class OrderService(ABC):
    @abstractmethod
    def create_delivery(self) -> Delivery:
        pass

    def confirm(self, number: int) -> str:
        delivery = self.create_delivery()
        return f"Заказ номер {number}: {delivery.instruction()}."

class PickupService(OrderService):
    def create_delivery(self) -> Delivery:
        return Pickup()

class CourierService(OrderService):
    def create_delivery(self) -> Delivery:
        return Courier()

@dataclass(frozen=True)
class MainDish:
    name: str

@dataclass(frozen=True)
class Drink:
    name: str

class MenuFactory(ABC):
    def create_dish(self) -> MainDish:
        pass

    def create_drink(self) -> Drink:
        pass

class ItalianMenu(MenuFactory):
    def create_dish(self) -> MainDish:
        return MainDish("Маргарита")

    def create_drink(self) -> Drink:
        return Drink("лимонад")

class KidsMenu(MenuFactory):
    def create_dish(self) -> MainDish:
        return MainDish("Мини-пицца")

    def create_drink(self) -> Drink:
        return Drink("яблочный сок")

def describe_combo(factory: MenuFactory) -> str:
    return f"{factory.create_dish().name} + {factory.create_drink().name}"

@dataclass(frozen=True)
class Pizza:
    dough: str
    sauce: str
    toppings: Tuple[str, ...]

class PizzaBuilder:
    def __init__(self):
        self._dough = "классическое"
        self._sauce = "томатный"
        self._toppings = []

    def dough(self, name: str):
        self._dough = name
        return self

    def sauce(self, name: str):
        self._sauce = name
        return self

    def add_topping(self, name: str):
        self._toppings.append(name)
        return self

    def build(self) -> Pizza:
        return Pizza(self._dough, self._sauce, tuple(self._toppings))

def main():
    print("1. Одиночка")
    first_register = OrderQueue()
    second_register = OrderQueue()
    first_register.add("Маргарита")
    print("2 кассы - одна очередь:", first_register is second_register)
    print("Заказ со второй кассы виден:", second_register.orders[-1])

    print("\n2. фабричный метод")
    for number, service in enumerate((PickupService(), CourierService()), start=1):
        print(service.confirm(number))

    print("\n3. абстрактная фабрика")
    print("Итальянское комбо:", describe_combo(ItalianMenu()))
    print("Хэппимилл:) :", describe_combo(KidsMenu()))

    print("\n4. строитель")
    builder = PizzaBuilder()
    builder.dough("тонкое").sauce("сливочный")
    builder.add_topping("Моцарелла").add_topping("грибы")
    pizza = builder.build()
    print(f"тесто: {pizza.dough}, соус: {pizza.sauce}, начинка: {', '.join(pizza.toppings)}")
main()
