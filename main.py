import logging
from functools import wraps

# Funksiyaga berilgan argumentlarni va natijani chop etadigan decorator
def log_args(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logging.info(f"Funksiya {func.__name__} boshlandi")
        logging.info(f"Funksiya {func.__name__} argumentlari: {args}, {kwargs}")
        result = func(*args, **kwargs)
        logging.info(f"Funksiya {func.__name__} natijasi: {result}")
        return result
    return wrapper

# Funksiya uchun log_args decoratorni qo'shing
@log_args
def summa(a, b):
    return a + b

# Funksiyani chaqiring
summa(5, 10)
