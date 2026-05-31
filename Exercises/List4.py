num = [1, 3, 5, 7, 9, 2, 4, 6]

for i in num[:]:       # num[:] creates a copy
    if i % 2 != 0:
        num.remove(i)

print(num)