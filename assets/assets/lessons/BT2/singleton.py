class Settings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.language = "en"
        return cls._instance

a = Settings()
b = Settings()
b.language = "ar"
print(a.language)     # "ar": a and b are the same object
print(a is b)
