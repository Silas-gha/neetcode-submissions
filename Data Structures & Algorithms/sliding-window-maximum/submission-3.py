from collections import Counter
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        left = 0
        right = k - 1
        window = nums[left:right+1]

        counts = Counter(window)
        highest = max(counts)
        
        output = [highest]

        while right < len(nums) - 1:
            counts[nums[left]] -= 1
            if counts[nums[left]] <= 0:
                del counts[nums[left]]


            right += 1
            counts[nums[right]] = counts.get(nums[right], 0) + 1

        
            highest = max(counts)
            output.append(highest)
            left += 1

    

        return output

        nums=[1,2,1,0,4,2,6]
k=3