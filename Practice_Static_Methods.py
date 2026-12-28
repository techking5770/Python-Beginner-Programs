
class Calculator:

    @staticmethod
    def add(num1, num2):
        return num1 + num2

    @staticmethod
    def subtract(num1, num2):
        return num1 - num2

    @staticmethod
    def multiply(num1, num2):
        return num1 * num2

    @staticmethod
    def divide(num1, num2):
        if num2 != 0:
            return num1 / num2
        else:
            return "Cannot divide by zero!"


# Calling Static Methods

print("Addition:", Calculator.add(10, 5))
print("Subtraction:", Calculator.subtract(10, 5))
print("Multiplication:", Calculator.multiply(10, 5))
print("Division:", Calculator.divide(10, 5))
