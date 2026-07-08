nums = [1, 2, 3, 4, 5]

left = 0
window_sum = 0
k = 3

for right in range(len(nums)):

    window_sum += nums[right]

    if right - left + 1 > k:
        window_sum -= nums[left]
        left += 1