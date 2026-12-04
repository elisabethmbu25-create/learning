def bubble_sort(numbers):
    numbers = numbers[:]
    for i in range(len(numbers)):
        for j in range(len(numbers) - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
    return numbers

print(bubble_sort([5, 2, 8, 1]))
print(bubble_sort([12, 8, 10, 6]))
print(bubble_sort([14.25, 16.35, 12.71]))

def binary_search(numbers, wanted):
    low = 0
    high = len(numbers) - 1
    while low <= high:
        middle = (low + high) // 2
        if numbers[middle] == wanted:
            return True
        elif numbers[middle] < wanted:
            low = middle + 1
        else:
            high = middle - 1
    return False

sorted_hours = [6, 8, 10, 12]
print(binary_search(sorted_hours, 10))
print(binary_search(sorted_hours, 9))