from functools import update_wrapper
from types import MethodType


# 3. Напишіть клас-декоратор, який кешує результати методів класу,
#    використовуючи аргументи методу як ключ для кешу.
#    Якщо метод викликається з тими ж аргументами — повертайте вже
#    обчислений результат із кешу.
#    Якщо ні — обчислюйте та зберігайте результат у кеші.
class CacheMethodDecorator:
    def __init__(self, orig_func):
        self.orig_func = orig_func
        self.cache = {}
        update_wrapper(self, orig_func)

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return MethodType(self, instance)

    def __call__(self, *args, **kwargs):
        key = str(args[1:]) + str(kwargs)

        if key in self.cache:
            print("Result returned from cache")
            return self.cache[key]

        print("Result calculated and saved to cache")
        result = self.orig_func(*args, **kwargs)
        self.cache[key] = result
        return result


class MathService:
    @CacheMethodDecorator
    def power_sum(self, a, b):
        return a ** 2 + b ** 2

    @CacheMethodDecorator
    def multiply_and_add(self, a, b, c):
        return a * b + c


def demo_cache_functor_decorator():
    print("Task 3:")

    service = MathService()

    print(service.power_sum(3, 4))
    print(service.power_sum(3, 4))
    print(service.power_sum(5, 2))

    print()
    print(service.multiply_and_add(2, 5, 1))
    print(service.multiply_and_add(2, 5, 1))
    print(service.multiply_and_add(3, 4, 2))
