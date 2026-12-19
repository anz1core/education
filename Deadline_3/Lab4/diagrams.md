## Задание 1.

```mermaid
classDiagram
    class SmartLight {
        +int brightness
        +String color
        -boolean is_on
        +turn_on()
        +turn_off()
        +set_color(String new_color)
    }
```

## Задание 2.

```mermaid
classDiagram
    class CreditCard {
        -String number
        -String cvc
        +String owner_name
        #double balance
        +pay(double amount) boolean
        -check_pin(String pin) boolean
    }
    note for CreditCard "pay вызывает check_pin"
```

## Задание 3.

```mermaid
classDiagram
    class Character {
        +String name
        +move()
    }
    class Archer {
        +shoot()
    }
    class Knight {
        +attack_sword()
    }
    Character <|-- Archer
    Character <|-- Knight
```

## Задание 4.

```mermaid
classDiagram
    class Playlist {
        +String name
        +List~Song~ songs
    }
    class Song {
        +String title
        +int duration
    }
    Playlist "0..*" o-- "0..*" Song : содержит
```

## Задание 5.

```mermaid
classDiagram
    class Order {
        +String status
        +List~Product~ products
        +DeliveryAgent delivery_agent
    }
    class Product {
        +String name
        +double price
    }
    class DeliveryAgent {
        +double speed
    }
    class Courier {
        +call_client()
    }
    class Drone {
        +fly()
    }
    Order "1" *-- "2..*" Product : содержит
    DeliveryAgent <|-- Courier
    DeliveryAgent <|-- Drone
    Order "0..*" o-- "1" DeliveryAgent : закреплён за
```

## Задание 6.

```mermaid
classDiagram
    class User {
        +int id
        +String username
        +String email
    }
    class Post {
        +int id
        +String content
        +DateTime created_at
    }
    class Comment {
        +int id
        +String text
        +DateTime created_at
    }
    User "0..1" o-- "0..*" Post : публикует
    Post "1" *-- "0..*" Comment : содержит
    User "0..1" -- "0..*" Comment : пишет
```

Агрегация позволяет сохранять посты после удаления аккаунта автора.
Композиция означает, что при удалении поста удаляются и его комментарии.
Связь пользователя с комментарием указывает его автора.
