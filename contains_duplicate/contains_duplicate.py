#Intuition My first try was comparing all letters one by one but I got a time limit limit exceeded. My second solution worked which is using set variable to see if any duplicate available.

# Approach I used set to see if any duplicate available in the list. Sets are only taking the variables one time and they don't containing any duplicate.

# Complexity - Time complexity: time complexity is O(n) because we only have 1 for loop. - Space complexity:  I store numbers in a set called seen. In the worst case, all numbers are different, so every number is added to the set and it grows to size n. The other variables (i, total_loop) are single numbers, so they only use constant space. O(n)

# Code]
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        total_loop=len(nums)

        seen=set()
        for i in range(total_loop):
            seen.add(nums[i])
            if(len(seen)==i):
                return(True)
        
        return(False)

