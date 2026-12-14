N = int(input())

votes = {}

for n in range (N):
    color = input()

    if color in votes:
        votes[color] +=1
    else:
        votes[color] = 1

winner = ""
highest_votes = 0

for color in votes:
    if votes[color] > highest_votes:
        highest_votes = votes[color]
        winner = color

print ("Most Popular:", winner)
print ("Votes:", highest_votes)