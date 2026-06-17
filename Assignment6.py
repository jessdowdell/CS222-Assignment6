# Define calculator class
class Calculator:
    # Return sum of two numbers
    def add(self, x, y):
        return x + y
    
    # Returns difference of two numbers
    def subtract(self, x, y):
        return x - y
    
    # Returns the product of two numbers
    def multiply(self, x, y):
        return x * y
    
    # Returns the result of x divided by y
    def divide(self, x, y):
        if y == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return x / y