from abc import ABC, abstractmethod


class PaymentSystem(ABC):
    @abstractmethod
    def pay(self, amount: float) -> None:
        pass

    @abstractmethod
    def refund(self, amount: float) -> None:
        pass


class CreditCardPayment(PaymentSystem):
    def pay(self, amount: float) -> None:
        print(f"Оплата картой: {amount}")

    def refund(self, amount: float) -> None:
        print(f"Возврат на карту: {amount}")


class PayPalPayment(PaymentSystem):
    def pay(self, amount: float) -> None:
        print(f"Оплата через PayPal: {amount}")

    def refund(self, amount: float) -> None:
        print(f"Возврат через PayPal: {amount}")


try:
    PaymentSystem()
except TypeError as error:
    print(error)
