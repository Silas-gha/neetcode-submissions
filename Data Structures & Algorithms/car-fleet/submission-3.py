class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = [[p,s] for p, s in zip(position, speed)]
        
        fleet = 1
        sorted_pairs = sorted(pairs)[::-1]

        curr_time = (target - sorted_pairs[0][0]) / sorted_pairs[0][1]

        for p, s in sorted_pairs:
                time = (target - p) / s 
                if time > curr_time:
                    fleet += 1
                    curr_time = time
            
                
        return fleet