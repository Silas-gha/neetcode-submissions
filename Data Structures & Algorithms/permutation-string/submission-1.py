class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
    
        s1_count={}
        for i in s1:
            s1_count[i]= s1_count.get(i, 0) + 1
        n = len(s1)

        left = 0
        right = n - 1
        window_count={}
        for i in range(left, right + 1):
            window_count[s2[i]] = window_count.get(s2[i], 0) + 1
        
        while right < len(s2):
            if window_count == s1_count:
                return True
            if right == len(s2) - 1:
                return False
            window_count[s2[left]] -= 1
            if window_count[s2[left]] == 0:
                del window_count[s2[left]]
            window_count[s2[right+1]] = window_count.get(s2[right+1], 0) + 1
            left+=1
            right+=1 

        return False