class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest_run=1
        current_run=1

        left=0
        right=1

        if s=="":
            return(0)


        check={}
        check[s[left]]=0

        while left<len(s)-1 and right<len(s):
            if s[right] not in check:
                current_run = right-left + 1
                longest_run=max(current_run, longest_run)
                check[s[right]]=right
                right+=1
                continue 
           
            left = max(check[s[right]] + 1, left)

            current_run = right-left + 1
            longest_run=max(current_run, longest_run)

            check[s[right]]=right
            right+=1
        return longest_run

        