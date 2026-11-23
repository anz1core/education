```mermaid
    classDiagram
        class SmartLight {
            +int brightness
            +String color
            -boolean is_on
            +turn_on()
            +turn_off()
            +set_color(new_color: String)
        }
```