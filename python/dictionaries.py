shift = {
    "worker": "Elisabeth",
    "hours": 8,
    "rate": 14.25,
    "place": "Florence"
}

print(shift["worker"])
print(shift["hours"])
print(shift["hours"] * shift["rate"])

shift["hours"] = 12
shift["date"] = "2026-12-04"

print("After the change:")
for key, value in shift.items():
    print(key, value)

print(f"Pay for {shift['hours']} hours = £{shift['hours'] * shift['rate']}")