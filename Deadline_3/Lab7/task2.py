class Employee:
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary

    @property
    def salary(self) -> float:
        return self._salary

    @salary.setter
    def salary(self, value: float) -> None:
        if value < 0:
            print("Зарплата не может быть отрицательной")
        self._salary = value


emp = Employee("John", 50000)
emp.salary = -100
emp.salary = 60000
print(emp.salary)
