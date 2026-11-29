word = (input(""))

vowels = 0
consonants = 0
hasA = False

for letter in word.lower():
    if letter in "a":
        hasA = True
    if letter in "aeiou":
        vowels += 1
    else:
        consonants += 1

print (vowels)
print (consonants)

if hasA:
    print ("Yes")
else:
    print ("No")
