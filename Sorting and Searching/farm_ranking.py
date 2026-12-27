numbers = []

for i in range(5):
    num = int(input())
    numbers.append(num)

numbers.sort(reverse=True)

print (numbers)

print ("Highest:",numbers[0])

print ("Lowest:",numbers[4])