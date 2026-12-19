nums = [2, 7, 11, 15]

def pairaddup(nums, target):
    for position in range(len(nums)):
        for numbers in range(position + 1, len(nums)):
            if nums[position] + nums[numbers] == target:
                return [position, numbers]

print(pairaddup([2, 7, 11, 15], 9))