N = int(input())
numbers1 = []
numbers2 = []

for i in range (N):
    num1 = int(input())
    numbers1.append(num1)

M = int(input())

for i in range (M):
    num2 = int(input())
    numbers2.append(num2)

numbers_two = set(numbers2)
numbers_one = set(numbers1)

common = numbers_one & numbers_two

print (len(common))