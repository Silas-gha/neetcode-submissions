class Solution:
    def trap(self, height: List[int]) -> int:
        total=0
        left_seen_height=[0] * len(height)
        right_seen_height= [0] * len(height)
        l_max=0
        r_max=0
        for i in range(0, len(height)):
            if height[i] > l_max:
                l_max = height[i]
            left_seen_height[i] = l_max

        for i in range(len(height)-1, -1, -1):
            if height[i] > r_max:
                r_max = height[i]
            right_seen_height[i] = r_max

        for i in range(1, len(height)-1):
            left = left_seen_height[i-1]
            right = right_seen_height[i+1]
            pos_height = min(left, right)
            water_height = pos_height - height[i]
            if water_height > 0:
                total += water_height
        
        return total



            

            

        

        