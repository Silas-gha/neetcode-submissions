class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        counts = {}

        for i in t:
            counts[i] = counts.get(i, 0) + 1
        
        left = 0
        right = len(t) - 1

        substring = ""
        length = len(s)

        t_substring = s[left:right+1]
        t_substring_counts = {}

        for i in t_substring:
            t_substring_counts[i] = t_substring_counts.get(i, 0) + 1

        while right < len(s):
            valid = True
            for c in counts:
                if t_substring_counts.get(c, 0) < counts[c]:
                    valid = False

            length_substring = right - left + 1
            if valid == True:
                if length_substring <= length:
                    substring = s[left:right+1]
                    length = length_substring
                t_substring_counts[s[left]] -= 1
                left += 1
                length_substring = right - left + 1
            else:
                right += 1
                if right == len(s):
                    break
                length_substring = right - left + 1
                t_substring_counts[s[right]] = t_substring_counts.get(s[right], 0) + 1
        
        return substring

