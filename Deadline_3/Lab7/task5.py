from dataclasses import dataclass


class LoggableMixin:
    def log(self, message: str) -> None:
        print(f"[INFO] {self.__class__.__name__}: {message}")


@dataclass(frozen=True)
class Product(LoggableMixin):
    name: str
    price: float
    weight: float
    is_available: bool

    def order_cost(self, quantity: int) -> float:
        return self.price * quantity


class Employee(LoggableMixin):
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary

    @property
    def salary(self) -> float:
        return self._salary

    @salary.setter
    def salary(self, value: float) -> None:
        if value < 0:
            raise ValueError("Зарплата не может быть отрицательной")
        self._salary = value


emp = Employee("Manager", 50000)
emp.log("Сотрудник создан")
