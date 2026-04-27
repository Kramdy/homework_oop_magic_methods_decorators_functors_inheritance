# 1. Створіть базовий клас Engine, який буде відповідати за керування двигуном:
#    Метод start_engine() повинен виводити повідомлення "Engine started".
#    Метод stop_engine() повинен виводити повідомлення "Engine stopped".
#
#    Створіть базовий клас Vehicle, який буде містити загальні властивості та методи для транспорту:
#    Атрибут max_speed для зберігання максимальної швидкості.
#    Метод drive() повинен виводити повідомлення "Driving at maximum speed of {max_speed}".
#
#    Реалізуйте клас Car, який наслідує функціонал від Engine і Vehicle:
#    Додайте атрибут model для зберігання назви моделі машини.
#    Перевизначте метод drive() так, щоб він виводив повідомлення "Car {model} is driving at {max_speed}".
#
#    Реалізуйте клас Boat, який також наслідує Engine і Vehicle:
#    Додайте атрибут type для зберігання типу човна (наприклад, моторний, вітрильний).
#    Перевизначте метод drive() так, щоб він виводив повідомлення "Boat of type {type} is sailing at {max_speed}".
#
#    Створіть клас AmphibiousVehicle, який наслідує Car і Boat:
#    Метод drive() повинен перевіряти, якщо транспортний засіб знаходиться на суші —
#    виводити повідомлення для машини, а якщо на воді — для човна.
#    Використовуйте атрибут is_on_land для визначення поточного стану.
class Engine:
    def start_engine(self):
        print("Engine started")

    def stop_engine(self):
        print("Engine stopped")


class Vehicle:
    def __init__(self, max_speed):
        self.max_speed = max_speed

    def drive(self):
        print(f"Driving at maximum speed of {self.max_speed}")


class Car(Engine, Vehicle):
    def __init__(self, model, max_speed):
        Vehicle.__init__(self, max_speed)
        self.model = model

    def drive(self):
        print(f"Car {self.model} is driving at {self.max_speed}")


class Boat(Engine, Vehicle):
    def __init__(self, boat_type, max_speed):
        Vehicle.__init__(self, max_speed)
        self.type = boat_type

    def drive(self):
        print(f"Boat of type {self.type} is sailing at {self.max_speed}")


class AmphibiousVehicle(Car, Boat):
    def __init__(self, model, boat_type, max_speed, is_on_land=True):
        Car.__init__(self, model, max_speed)
        self.type = boat_type
        self.is_on_land = is_on_land

    def drive(self):
        if self.is_on_land:
            print(f"Car {self.model} is driving at {self.max_speed}")
        else:
            print(f"Boat of type {self.type} is sailing at {self.max_speed}")


def demo_transport_inheritance():
    print("Task 1:")

    car = Car("Toyota Corolla", 180)
    boat = Boat("motor boat", 90)
    amphibious = AmphibiousVehicle("Amphi Explorer", "sailing boat", 120, True)

    car.start_engine()
    car.drive()
    car.stop_engine()

    print()
    boat.start_engine()
    boat.drive()
    boat.stop_engine()

    print()
    amphibious.start_engine()
    amphibious.drive()
    amphibious.is_on_land = False
    amphibious.drive()
    amphibious.stop_engine()
