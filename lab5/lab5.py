from abc import*
from functools import*

class Menu(ABC):
    def price(self, name: str) -> int:
        pass

class PizzaMenu(Menu):
    def __init__(self):
        self.prices = {"Маргарита": 450, "Четыре сыра": 600}

    def price(self, name: str) -> int:
        print("запрос в каталог:", name)
        return self.prices[name]

class CachdMenu(Menu):
    def __init__(self, menu: Menu):
        self._lookup = lru_cache(maxsize=32)(menu.price)

    def price(self, name: str) -> int:
        return self._lookup(name)

class Channel(ABC):
    def send(self, message: str) -> None:
        pass

class Screen(Channel):
    def send(self, message: str) -> None:
        print("[Экран]", message)

class PrinterChekov(Channel):
    def send(self, message: str) -> None:
        print("[Чек]", message)

class OrderN(ABC):
    def __init__(self, channel: Channel):
        self.channel = channel

    def show(self, number: int) -> None:
        pass

class AcceptedWW(OrderN):
    def show(self, number: int) -> None:
        self.channel.send(f"Заказ н. {number} принят.")

class ReadyNotice(OrderN):
    def show(self, number: int) -> None:
        self.channel.send(f"Заказ н. {number} готов.")

class OldRegister:
    def get_kopecks(self, product: str) -> int:
        return {"Маргарита": 45000, "Четыре сыра": 60000}[product]

class RegAdap(Menu):
    def __init__(self, register: OldRegister):
        self._register = register

    def price(self, name: str) -> int:
        rubles, remainder = divmod(self._register.get_kopecks(name), 100)
        if remainder:
            raise ValueError("Цена  целых рублях!!!")
        return rubles

def main():
    print("Прокси - (два обращения - одна позиция)")
    menu = CachdMenu(PizzaMenu())
    for attempt in (1, 2):
        print(f"  обращение {attempt}: {menu.price('Маргарита')} руб.")

    print("Мост - два события и два способа вывода")
    for channel in (Screen(), PrinterChekov()):
        AcceptedWW(channel).show(17)
        ReadyNotice(channel).show(17)

    print("Адаптер - чтение цены из старой кассы")
    adapted_menu = RegAdap(OldRegister())
    print(f"  Четыре сыра: {adapted_menu.price('Четыре сыра')} руб.")
main()
