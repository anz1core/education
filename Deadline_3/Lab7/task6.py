class DatabaseConfig:
    _instance = None

    def __new__(cls, db_name: str, user: str, password: str):
        if cls._instance is None:
            instance = super().__new__(cls)
            instance.db_name = db_name
            instance.user = user
            instance.password = password
            cls._instance = instance
        return cls._instance


conf1 = DatabaseConfig("shop_db", "admin", "123")
conf2 = DatabaseConfig("users_db", "root", "000")

print(conf1 is conf2)
print(conf2.db_name)
