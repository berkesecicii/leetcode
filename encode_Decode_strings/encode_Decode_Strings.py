class Solution:

    def encode(self, strs: List[str]) -> str:
        string_trans=str()
        count=int()
        for i in range(len(strs)):
            count=0
            for j in range(len(strs[i])):
                count+=1
            count=str(count)
            string_trans+=count+"#"+strs[i]
        return string_trans
                

        


    def decode(self, s: str) -> List[str]:
        i=0
        decoded_back = []

        while i < len(s):
            count=i
            while s[count] != '#':
                count+=1

            length = int(s[i:count])        
            word = s[count + 1 : count + 1 + length]  
            decoded_back.append(word)
            i = count + 1 + length   

        return decoded_back  
            

        
        

