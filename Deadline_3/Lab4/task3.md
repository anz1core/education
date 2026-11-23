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