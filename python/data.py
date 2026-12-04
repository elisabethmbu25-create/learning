import csv

total_pay = 0
total_hours = 0
shifts = 0

with open("shifts.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        hours = int(row["hours"])
        rate = float(row["rate"])
        pay = hours * rate
        total_pay = total_pay + pay
        total_hours = total_hours + hours
        shifts = shifts + 1
        print(f"{row['worker']} worked {hours} hours at {row['place']} = £{pay}")

print(f"Total shifts: {shifts}")
print(f"Total hours: {total_hours}")
print(f"Total pay: £{total_pay}")
print(f"Average pay per shift: £{total_pay / shifts}")