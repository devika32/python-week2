student = {
    "name": "Devuty",
    "age": 21,
    "cgpa": 9.31,
    "branch": "CSE"
}

# Add new key
student["city"] = "Alappuzha"

# Update existing key
student["age"] = 22

# Remove a key
del student["branch"]

print(student)