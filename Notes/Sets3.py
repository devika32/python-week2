# Real use case 1 — remove duplicates from a list
names = ["Devika", "Rahul", "Devika", "Priya", "Rahul"]
unique_names = list(set(names))
print(unique_names)

# Real use case 2 — check if item exists (faster than list)
students = {"Devika", "Rahul", "Priya"}
print("Devika" in students)  # True
print("John" in students)    # False