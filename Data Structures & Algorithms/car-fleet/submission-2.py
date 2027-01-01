class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = [[p,s] for p, s in zip(position, speed)]
        
        stack = []

        for p, s in sorted(pairs)[::-1]:
            if stack:
                t1 = (target - stack[-1][0]) / stack[-1][1]
                t2 = (target - p) / s 
                if t2 > t1:
                    stack.append((p, s))
            else:
                stack.append((p, s))
                
        return(len(stack))