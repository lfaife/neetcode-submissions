#U: Look at two strings, and check whether the two strings have same characters regardless of order. 
# no mention of time complexity. Use zip function.
#M: zip function, hashmap using dictionary, counting
#P: Create a dictionary named dict, create a for loop with zip function to loop through both strings, if dictionary key value is < 2, its not an anagram.

# Edge case: if lengths of strings not same, return false

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        # Set dictionary
        anagramChecklist = {}
        # Create for loop of s, t using zip function
        for firstString, secString in zip(s, t):
            # increment for characters from s, decrement for characters from t
            anagramChecklist[firstString] = anagramChecklist.get(firstString, 0) + 1 
            anagramChecklist[secString] = anagramChecklist.get(secString, 0) - 1
        # Create another for loop to check dict counts
        for count in anagramChecklist.values():
            # If any count is not 0, character frequencies do not match
            if count != 0:
                return False
        return True
