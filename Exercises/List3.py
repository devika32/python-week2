numbers = [3, 7, 1, 9, 4]
largest = numbers[0]    # assume first is largest

for i in numbers:
    if i > largest:
        largest = i   

print(f"Largest is {largest}")