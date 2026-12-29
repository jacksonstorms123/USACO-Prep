numbers = []

N = 5

for i in range(N):
    num = int(input())
    numbers.append(num)

unique_numbers = set(numbers)

user_number = int(input())

if (user_number in unique_numbers):
    print ("YES")
else:
    print("NO")