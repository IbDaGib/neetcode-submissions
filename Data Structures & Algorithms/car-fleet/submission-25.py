class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack  = []
        cars = sorted(zip(position, speed))
        for p, s in reversed(cars):
            t = (target-p)/s
            if not stack or t > stack[-1]:
                stack.append(t)
                
        return len(stack)