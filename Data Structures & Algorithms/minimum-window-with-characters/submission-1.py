class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        window = {}
        required = Counter(t)
        needed = len(required)
        satisfied = 0
        best_len = float("inf")
        best_start = 0
        left =0

        #iterate through the s string usin right 

        for right, char in enumerate(s):
            # add to window 
            window[char] = window.get(char,0)+1

            # char in t and count is met 
            if char in required and required[char] == window[char]:
                satisfied +=1
            
            # all characters and required are there in correct counts but need to check string len
            while satisfied == needed:

                #mark window length
                window_len =right-left+1
                #chop from left 
                if window_len<best_len:
                    best_len=window_len
                    best_start =left
                
                outgoing = s[left]
                window[outgoing]-=1

                if outgoing in required and window[outgoing]< required[outgoing]:
                    satisfied-=1
                
                #increment left 
                left+=1
        
        if best_len == float("inf"):
            return ""
        
        return s[best_start:best_start+best_len]





