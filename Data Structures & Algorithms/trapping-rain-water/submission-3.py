class Solution:
    def trap(self, height: List[int]) -> int:
        total=0
        l_max=height[0]
        r_max=height[len(height)-1]

        left=1
        right=len(height)-2
        
        while left<=right:
            if height[left]>l_max:
                l_max = height[left]
            if height[right]>r_max:
                r_max = height[right]
        
            if l_max < r_max:
                total += l_max - height[left]
                left += 1
            if r_max <= l_max:
                total += r_max - height[right]
                right -= 1
        
        return total



            

            

        

        