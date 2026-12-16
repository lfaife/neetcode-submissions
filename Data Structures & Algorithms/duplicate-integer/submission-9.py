# U: Check a list to see if a value appears more than once in the list. TComplexity & SComplexity is O(n).
# M: Frequency map
# P: Create a dictionary, set for loop for nums, check if index in nums is not in dictionary, if not add. if index found in dict, return False
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # dict created called seen{}
        seen = set()
        # for loop of index in nums
        for index in nums:
            # check if index not in seen:
            if index in seen:
                # place index in dictionary, increate count + 1
                return True
            seen.add(index)
        return False

        