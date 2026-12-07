class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        run=1

        left=0
        right=1

        if s=="":
            return(0)


        check={}
        check[s[left]]=0

        while right<len(s):

            if s[right] in check: 
                left = max(check[s[right]] + 1, left)

            run=max(right-left + 1, run)
            check[s[right]]=right
            right+=1
                 
        return run

        