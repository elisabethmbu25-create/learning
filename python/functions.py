def greet(name):
    return f"Hello, {name}, welcome back to Python!"

def calculate_pay(hours):
    rate = 14.25
    return hours * rate

def add_numbers(a, b):
    return a + b

print(greet("Elisabeth"))
print(greet("Mary"))

print(calculate_pay(8))
print(calculate_pay(12))

print(add_numbers(20, 8))