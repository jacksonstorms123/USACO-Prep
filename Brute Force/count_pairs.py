pairs = 0

numbers = [3, 8, 5, 2, 9, 6]

for i in range(len(numbers)):
    for j in range (i + 1, len(numbers)):
        if numbers[i] + numbers[j] == 11:
            pairs += 1

print (pairs)