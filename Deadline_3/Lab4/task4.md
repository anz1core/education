```mermaid
    classDiagram
        class Playlist {
            +String name
            +List~Song~ songs
            +addSong(Song song) void
            +removeSong(Song song) void
        }

        class Song {
            +String title
            +int duration
        }

        Playlist  o--  Song : содержит
```
