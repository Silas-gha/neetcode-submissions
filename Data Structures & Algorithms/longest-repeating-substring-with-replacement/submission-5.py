class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        highest = 0

        start = 0
        end = 0

        longest = 0
        while end < len(s):
            length = end - start + 1
            count[s[end] ]= count.get(s[end], 0) + 1

            if count[s[end]] > highest:
                highest = count[s[end]]
            
            if length - highest <= k:
                longest = max(longest, length)
            else:
                count[s[start]] -= 1
                start += 1
            end += 1
    
        return longest
        