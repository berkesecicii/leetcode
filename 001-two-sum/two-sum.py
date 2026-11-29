#Intuition My first thought to solve this question was brute forcing each element of the list with adding next one and comparing if thir result equal to targeted number. If not, continue with other adjecent until find or finish the list.]

#Approach I was know that we need to use nested loop when we need to adding 2 number in same list. I started to build my nested list and adjust the parameters of for loops.

#Complexity The time complexity is O(n²) because the solution uses a nested loop: for each element, the inner loop checks every element after it, so thenumber of checks grows with n × n. The space complexity is O(19) BecauseI only use a few extra variables (i, j, and total), and their numbers stays the same no matter how big the input is, so the extra memory is constant.

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
       
        for i in range(len(nums)):
            total=0
            for j in range(i+1,len(nums)):
                total=nums[i]+nums[j]
                if(total==target):
                    return(i,j)


        
