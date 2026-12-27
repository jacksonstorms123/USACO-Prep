numbers = [10, 20, 30, 40, 50]

target = int(input())

if target in numbers:
    print (numbers.index(target))
else:
    print("NOT FOUND")