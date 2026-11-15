score1 = int(input())
score2 = int(input())
score3 = int(input())

total = (score1 + score2 + score3)
average = total/3

print (f"The Total is {total}")
print (f"The Average is {average}")

if average >= 70:
    print ("PASS")
else:
    print ("FAIL")