#Write a function that returns True if any number appears twice, else False. Aim for O(n) time using a dict.

def has_duplicate(nums):
    seen = {}
    for i, n in enumerate(nums):
        if n in seen:
            return True
        seen[n] = i
    return False

print(has_duplicate([1, 2, 3, 1]))  # True
print(has_duplicate([1, 2, 3, 4]))  # False


#Two sum: TC-> O(n)
def two_sum(nums, target):
    seen = {}
    for i,n in enumerate(nums):
        if target - n  in seen:
            return [seen[target - n], i]
        seen[n] = i
    return []

print(two_sum([2,7,8,10], 9))


## Two sum -> Brute force and TC: O(n^2)
def two_sum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):   # start at i + 1 so you never pair a number with itself
            if nums[i] + nums[j] == target:
                return [i, j]
    return []

print(two_sum([2, 7, 11, 15], 9))   # [0, 1]