class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        counts = {}

        for i in t:
            counts[i] = counts.get(i, 0) + 1
        
        left = 0
        right = len(t) - 1

        b_left = 0
        b_right = 0
    
        length = len(s)

        t_substring = s[left:right+1]
        t_substring_counts = {}

        
        for i in t_substring:
            t_substring_counts[i] = t_substring_counts.get(i, 0) + 1

        formed = 0

        for i in counts:
            if t_substring_counts.get(i, 0) >= counts[i]:
                formed +=1 
                
        while right < len(s):

            length_substring = right - left + 1
            if formed == len(counts.keys()):
                if length_substring <= length:
                    b_left = left
                    b_right = right+1
                    length = length_substring
                if s[left] in counts and t_substring_counts[s[left]] == counts[s[left]]:
                    formed -= 1
                t_substring_counts[s[left]] -= 1
                left += 1
            else:
                right += 1
                if right == len(s):
                    break
                t_substring_counts[s[right]] = t_substring_counts.get(s[right], 0) + 1
                if s[right] in counts and t_substring_counts[s[right]] == counts[s[right]]:
                    formed += 1
                    
        
        return s[b_left:b_right]

