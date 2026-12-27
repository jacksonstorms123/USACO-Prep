fields = int(input())

values = []

for i in range (fields):
    value = int(input())
    values.append(value)

target = int(input())

found = False

for j in range (len(values)):
    for k in range (j + 1, len(values)):
        if values[j] + values[k] == target:
            found = True

if found:
    print ("Yes")
else:
    print ("No")