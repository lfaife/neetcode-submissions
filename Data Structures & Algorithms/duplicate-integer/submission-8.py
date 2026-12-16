# U: if array value appears more than once, return True. if not, return False
# M: set function, for loop, dictionaries, list,
# P: compare lengths of nums list and set nums list

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        return len(nums) != len(set(nums))
        

            
