```mermaid
    classDiagram
        class Order {
            +String status
            +List~Product~ products
            +Courier courier
        }
        class Product {
            +String name
            +double price
        }
        class Courier {
            +double speed
        }
        class Driver {
            +callClient()
        }
        class Drone {
            +fly()
        }
        Order  *--  Product : содержит
        Courier <|-- Driver
        Courier <|-- Drone
        Order  o--  Courier : назначено
```