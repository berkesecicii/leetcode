#we're getting a integer array and returning product of all elements for each [i]. but while multiplying dont multiply the [i] in [i] equation. cannot use nested loops or recursive algoritms because question asking from us O(n) which is just one loop or you can use loops after each other.

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        output_array=[int] #I needed to create a new one because if we work on inputted array, we can lose data while working on integers and cannot use previous members while working on next members of array.

        calculator=1
        output_array = [1] * len(nums)
        for i in range(len(nums)):  
            output_array[i]=calculator
            calculator*=nums[i] 
        calculator=1
        for i in reversed(range(len(nums))):
            output_array[i]*=calculator
            calculator*=nums[i] 
        
        return output_array



