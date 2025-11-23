nums = [1, 5, 6, 4, 3]
target = 8

def find_indices(nums, target):
    for i in range(len(nums)):
        for j in range(len(nums)):
            if i != j and nums[i] + nums[j] == target:
                return [i, j]
    return None

print(find_indices(nums, target))  # [1, 4] because 5 + 3 = 8