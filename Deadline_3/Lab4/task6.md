```mermaid    
    classDiagram
        class User {
            +int id
            +String username
            +String email
            +createPost(String text) Post
            +addComment(Post post, String text) Comment
        }

        class Post {
            +int id
            +String content
            +DateTime createdAt
            +List~Comment~ comments
            +addComment(Comment comment) void
        }

        class Comment {
            +int id
            +String text
            +DateTime createdAt
        }

        User  o--  Post : публикует
        Post  *--  Comment : содержит
        User  -->  Comment : пишет
```

Комментарий: 

    Связь "публикует" между User и Post указывает на то, что пользователь может создавать несколько постов, но каждый пост создает только один пользователь.

    Связь "содержит" между Post и Comment указывает на то, что один пост может содержать множество комментариев, но каждый комментарий относится к только одному посту.
    
    Связь "пишет" между User и Comment указывает на то, что пользователь может писать множество комментариев, но каждый комментарий создает только один пользователь.