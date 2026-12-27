numbers = [2, 4, 6, 8, 10]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        for k in range (j + 1, len(numbers)):
            if numbers[i] + numbers[j] + numbers[k] == 18:
                print (numbers[i],numbers[j],numbers[k])