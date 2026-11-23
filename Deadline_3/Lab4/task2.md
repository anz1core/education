```mermaid
    classDiagram
        class CreditCard {
            +String owner_name
            #double balance
            -String number
            -int cvc
            +pay(amount: double): boolean
            -check_pin(pin: int): boolean
        }
```