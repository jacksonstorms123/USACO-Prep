numbers = [2, 3, 2, 5, 3, 2, 7, 5]
nums = {}

for number in numbers:
    if number in nums:
        nums[number] += 1
    else:
        nums[number] = 1

print (nums)