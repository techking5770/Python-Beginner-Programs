class Animal:

    def sound(self):
        print("Animals make different sounds.")


class Dog(Animal):

    def sound(self):
        print("Dog barks: Woof Woof!")


class Cat(Animal):

    def sound(self):
        print("Cat says: Meow Meow!")


# Creating Objects

animal = Animal()
dog = Dog()
cat = Cat()


# Calling Methods

animal.sound()
dog.sound()
cat.sound()
