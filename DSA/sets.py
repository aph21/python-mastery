import time

big_list = list(range(10_000_000))
big_set = set(big_list)

start = time.time()
print(9_999_999 in big_list)
print("list took", time.time() - start, "seconds")

start = time.time()
print(9_999_999 in big_set)
print("set took", time.time() - start, "seconds")

#Write a function count_unique(names) that returns how many different names are in the list.
#count_unique is the function's name, not the list. The list comes in as the input called names. So you want the length of something made from names.
#len(names) alone would give 5, because the list still has the duplicate "Anju" and "Ravi". What do you need to do to names first so the duplicates disappear? (Think back to Part 1: set(nums) turned [1, 2, 2, 3] into {1, 2, 3}.)

def count_unique(names): 
    return len(set(names))

print(count_unique(["Anju", "Ravi", "Anju", "Priya", "Ravi"]))   # should print 3



# CONTAINES DUPLICATE-> Given a list of numbers nums, return True if any number appears at least twice, and False if every number is different.


def containsDuplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

print(containsDuplicate([1,2,1,3,4,2]))
print(containsDuplicate([1, 2, 3, 4]))   # should be False