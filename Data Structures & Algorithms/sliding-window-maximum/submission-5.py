from collections import Counter
from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        left = 0
        right = k - 1
        window = nums[left:right+1]

        q = deque([])

        for i in range(len(window)):
            while q and nums[q[-1]] < window[i]:
                q.pop()
            q.append(i)
    
        output = [nums[q[0]]]

        

        while right < len(nums) - 1:

            left += 1
            if q[0] < left:
                q.popleft()

            
            right += 1
    
            while q and nums[q[-1]] < nums[right]:
                q.pop()
            q.append(right)

            

        
            highest = nums[q[0]]
            output.append(highest)

    

        return output

    