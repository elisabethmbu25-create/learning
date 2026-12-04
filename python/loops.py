foods = ["Eru leaves", "Rice", "Beans", "Stew"]

print("My foods:")
for food in foods:
    print(food)

print("Counting to 5:")
for num in range(1, 6):
    print(num)

print("My pay for 8, 10 and 12 hours:")
hours_list = [8, 10, 12]
total_pay = 0
for hours in hours_list:
    pay = hours * 14.25
    total_pay = total_pay + pay
    print(f"{hours} hours = £{pay}")

print(f"Total pay = £{total_pay}")

print("Counting down with while:")
count = 5
while count > 0:
    print(count)
    count = count - 1
print("Go!")