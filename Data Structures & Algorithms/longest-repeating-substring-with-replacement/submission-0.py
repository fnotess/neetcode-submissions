class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        longest = 0
        count = {}
        left = 0

        for right, char in enumerate(s):
              count[char] = count.get(char,0)+1

                #window size - max frequence 
              while (right-left+1)- max(count.values())>k:
                #shrink window also adjust the hashmao
                count[s[left]] = count[s[left]]-1
                left = left+1
              
              longest = max(longest, right-left+1)

        return longest



        # while i<j:
        #     if s[i]==s[j]:
        #         if len(s[i+1,j-1])==k:
        #             s[i+1] = s[i]
        #             s[j-1] = s[j]
        #     else:
        #         # corner 2 nor equal 


            
        