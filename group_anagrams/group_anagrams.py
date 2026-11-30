# Intuition in my first thought i was know that i need to create a dict to solve this problem. with help of dict we can categorize each anagrams in groups.

# Approach I created a dict then as a key I sorted each list member and put them as a key to my new dict. then i check each time with if else if new member im checking from list is anagram to previous ones or not. then lastly I returns values of dict not keys. problems asking the values.

# Complexity- Time complexity: Time complexity in this question is n(klogk) because we just used one for loop but inside of loop, we have a sort functionality for each string. Big O(n*klogk) - Space complexity: Space complexity is n because it's effecting our data storage. if list longer our loop longer and da a we storing is increasing.     O(n)

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        Is_anagram={}
        
        for i in range(len(strs)):
            key="".join(sorted(strs[i]))
            if key not in Is_anagram:
                Is_anagram[key]=[strs[i]]
            else:
                Is_anagram[key].append(strs[i])
               
        return list(Is_anagram.values())
