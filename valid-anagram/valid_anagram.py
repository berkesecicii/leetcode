# Intuition My first thought for solving this problem was creating two set for each words and compering them but this solution was not sufficient. We have dict variable (python hash) and this variable can help us to counting how many letter how many times used in words. I used this variable and compared two dict if they have same has map or not.

# Approach My final approach was trying to use unefficent set variable but it showed that I need to use better solution. I started to create 2 dict and then I started to load them with words. And after that, I compered both of them if they are same.

# Complexity - Time complexity: Time complexity for this solution is n+n+1 and Big O is basically n. We didn't use nested loops or anything and this is showing we find or almost the best possible approach. - Space complexity: Space complexity is O(1) becuase even input is bigger or not, our dict variables only storing 26 letters.


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict_1={}
        dict_2={}
        for i in range(len(s)):
            dict_1[s[i]]=dict_1.get(s[i],0)+1
        for i in range(len(t)):
            dict_2[t[i]]=dict_2.get(t[i],0)+1
        if(dict_1==dict_2):
            return True
        return False

