from abc import*
from dataclasses import*
from typing import*

@dataclass(frozen=True)
class Pizza:
    name: str
    price: int

class PricingStrategy(ABC):
    def calculate(self, total: int) -> int:
        pass

class RegularPrice(PricingStrategy):
    def calculate(self, total: int) -> int:
        return total

class ComboPrice(PricingStrategy):
    def calculate(self, total: int) -> int:
        return total - 100 if total >= 1000 else total

class CashRegister:
    def __init__(self, strategy: PricingStrategy):
        self.strategy = strategy

    def amount_due(self, items: List[Pizza]) -> int:
        return self.strategy.calculate(sum(item.price for item in items))

class Handler(ABC):
    def __init__(self, successor: Optional["Handler"] = None):
        self.successor = successor

    def response(self, topic: str) -> Optional[str]:
        pass

    def handle(self, topic: str) -> str:
        answer = self.response(topic)
        if answer is not None:
            return answer
        if self.successor is not None:
            return self.successor.handle(topic)
        return "обработчик не найден("

class Cashier(Handler):
    def response(self, topic: str) -> Optional[str]:
        if topic == "оплата":
            return "кассир проверит оплату."
        return None

class Chef(Handler):
    def response(self, topic: str) -> Optional[str]:
        if topic == "состав":
            return "повар уточнит состав."
        return None

class MenuIterator(Iterator[Pizza]):
    def __init__(self, items: List[Pizza]):
        self._items = items
        self._index = 0

    def __next__(self) -> Pizza:
        if self._index >= len(self._items):
            raise StopIteration
        item = self._items[self._index]
        self._index += 1
        return item
class Menu:
    def __init__(self, items: List[Pizza]):
        self._items = list(items)

    def __iter__(self) -> MenuIterator:
        return MenuIterator(self._items)

def main():
    menu = Menu([Pizza("Маргарита", 450), Pizza("Четыре сыра", 600)])
    print("позиции меню:")
    for pizza in menu:
        print(f"  {pizza.name}: {pizza.price} руб.")

    print("\nзаказ по одной пицце каждого вида:")
    order = list(menu)
    register = CashRegister(RegularPrice())
    print(f"  обычная цена - {register.amount_due(order)} руб.")
    register.strategy = ComboPrice()
    print(f"  цена по акции - {register.amount_due(order)} руб.")

    print("\nобращения сначала поступают кассиру")
    support = Cashier(Chef())
    for topic in ("оплата", "состав", "парковка"):
        print(f"  {topic}: {support.handle(topic)}")
main()
