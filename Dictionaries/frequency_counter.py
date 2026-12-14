numbers = [4, 2, 4, 3, 2, 4, 5, 3]

frequency = {}

for number in numbers:
    if number in frequency:
        frequency[number] =+1
    else:
        frequency[number] = 1

print (frequency)