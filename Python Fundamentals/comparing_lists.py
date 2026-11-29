n = int(input())

mornings = []
afternoons = []

for measurements in range (n):
    amount = int(input())
    mornings.append(amount)

for measurements in range (n):
    amount = int(input())
    afternoons.append(amount)

totalmorning = 0

for amount in mornings:
    totalmorning += amount

totalafternoon = 0

for amount in afternoons:
    totalafternoon += amount

total = totalafternoon - totalmorning

warmer = 0

colder = 0

for i in range (n):
    if afternoons[i] > mornings[i]:
        warmer += 1
    elif mornings[i] > afternoons[i]:
        colder += 1

print (warmer)
print (colder)
print (total)