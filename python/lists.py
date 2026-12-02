subjects = ["Eru", "Rice", "Beans", "Stew", "Fish"]

print(subjects)
print(subjects[0])
print(subjects[2])
print(len(subjects))

subjects.append("JavaScript")

print("After adding JavaScript:")
for subject in subjects:
    print(subject)