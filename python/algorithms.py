def linear_search(foods, wanted):
    for food in foods:
        if food == wanted:
            return True
    return False

foods = ["Eru leaves", "Rice", "Beans", "Stew"]

print(linear_search(foods, "Beans"))
print(linear_search(foods, "Fish"))
print(linear_search(foods, "Rice"))

def find_biggest(numbers):
    biggest = numbers[0]
    for num in numbers:
        if num > biggest:
            biggest = num
    return biggest

print(find_biggest([8, 10, 12, 6]))
print(find_biggest([14.25, 16.35, 12.71]))