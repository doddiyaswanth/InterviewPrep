nums = [1, 2, 3, 4]

prefix = [0]

for num in nums:
    prefix.append(prefix[-1] + num)

print(prefix)