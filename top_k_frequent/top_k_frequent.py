# Intuitionwhen i first see the problem. I was know that if we use hash maping to these values in list, we can calculate how many each of them exist in the list.

# Approach i created i dict, load them to my dict based on if they still in dict or new key coming. then I sorted based on values in dict and reverse it because problem asking most frequent ones.

# Complexity - Time complexity: time complexity is nlogn because we used sorted. O(nlogn) - Space complexity: space complexity is n because stored data increasing based on length of nums


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        top_Frequent={}
        for i in range(len(nums)):
            if(nums[i] not in top_Frequent):
                top_Frequent[nums[i]]=(1)
            else:
                top_Frequent[nums[i]]+=1
       
        result= sorted(top_Frequent,key=top_Frequent.get, reverse=True)

        return result[:k]
        

                        
        
