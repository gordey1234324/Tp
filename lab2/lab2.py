from abc import*
from itertools import*

class GameObject:
    _ids = count(1)

    def __init__(self, name: str, x: int, y: int):
        self._id = next(self._ids)
        self._name = name
        self._x = x
        self._y = y

    def getId(self) -> int:
        return self._id

    def getName(self) -> str:
        return self._name

    def getX(self) -> int:
        return self._x

    def getY(self) -> int:
        return self._y

class Unit(GameObject):
    def __init__(self, name: str, x: int, y: int, hp: float):
        super().__init__(name, x, y)
        if hp < 0:
            raise ValueError("Здоровье должно быть >= 0.")
        self._hp = float(hp)

    def isAlive(self) -> bool:
        return self._hp > 0

    def getHp(self) -> float:
        return self._hp

    def receiveDamage(self, dmg: float) -> None:
        if dmg < 0:
            raise ValueError("Урон должен быть >= 0.")
        self._hp = max(0.0, self._hp - dmg)

class Building(GameObject):
    def __init__(self, name: str, x: int, y: int, built: bool = True):
        super().__init__(name, x, y)
        self._built = built

    def isBuilt(self) -> bool:
        return self._built

class Attacker(ABC):
    def attack(self, unit: Unit) -> None:
        pass

class Moveable(ABC):
    def move(self, x: int, y: int) -> None:
        pass

class Archer(Unit, Attacker, Moveable):
    dmg = 15.0

    def attack(self, unit: Unit) -> None:
        if self.isAlive():
            unit.receiveDamage(self.dmg)

    def move(self, x: int, y: int) -> None:
        if self.isAlive():
            self._x, self._y = x, y

class Fort(Building, Attacker):
    dmg = 40.0

    def attack(self, unit: Unit) -> None:
        if self.isBuilt():
            unit.receiveDamage(self.dmg)

class MobileHome(Building, Moveable):
    def move(self, x: int, y: int) -> None:
        if self.isBuilt():
            self._x, self._y = x, y

def main():
    archer = Archer("Лучник", 0, 0, 60)
    fort = Fort("Крепость", 3, 0)
    dom = MobileHome("Дом на колёсах", 0, 2)
    unit = Unit("Враг", 2, 1, 50)

    for obj in (archer, fort, dom, unit):
        print(f"№{obj.getId()} {obj.getName()} в точке ({obj.getX()}, {obj.getY()})")
    for obj in (archer, dom):
        obj.move(obj.getX() + 1, obj.getY())
        print(f"{obj.getName()} переместился в ({obj.getX()}, {obj.getY()})")

    print(f"Здоровье врага до атаки: {unit.getHp():g}")
    for attacker in (archer, fort):
        attacker.attack(unit)
        print(f"{attacker.getName()} атакует. Здоровье врага: {unit.getHp():g}")
    if not unit.isAlive():
        print("Враг убит.")
main()