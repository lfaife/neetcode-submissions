# U: Given an integer array, return boolean of true or false if array has two identical numbers. Array is o(n)
# M: Dictionary, counter, set() function, for loop, 
# P: set a counter var to 0, create for loop of nums, check value of i to i + 1, if equal, return true, if i + 1 equals len() of list, leave loop and return false

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counts = {}

        for num in nums:
            counts[num] = counts.get(num, 0) + 1
            if counts[num] > 1:
                return True

        return False
        
# What I learned: Need to create a better Plan at the start