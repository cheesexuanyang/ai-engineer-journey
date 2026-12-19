def two_sum(nums, target):
    for number in range(len(nums)):
        for numbers in range(number + 1, (len(nums))):
            if nums[number] + nums[numbers] == target:
                return number, numbers

print(two_sum([2, 7, 11, 15], 9))   # [0, 1]
print(two_sum([3, 2, 4], 6))        # [1, 2]
print(two_sum([3, 3], 6))           # [0, 1]