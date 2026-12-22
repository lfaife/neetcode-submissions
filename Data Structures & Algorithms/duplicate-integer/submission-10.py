# U: Check array to see if there are any duplicates inside
# M: Frequency Map, sorting, brute force, double and single for loop
# P: Create dictionary = count, loop through array, and for every new value, place into dictionary, and if value already inside, add 1. Create another if statement to check if value is already in dict, if so return True, at tend return False if otherwise

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # create dict of count
        count = {}
        # loop through nums using val
        for val in nums:
            # add to count for every new integer, and increment by 1 for old integers
            count[val] = count.get(val, 0) + 1

            # check if value is already in dict
            if count.get(val, 0) > 1:
                return True
        # if no, return False
        return False
        