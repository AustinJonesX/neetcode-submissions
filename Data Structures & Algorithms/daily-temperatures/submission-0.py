class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        stack = []
        res = [0] * n

        for temp, i in enumerate(temperatures):
            while not stack and temp > stack[-1][0]:
                index = stack.pop()[1]
                res[index] = i - index
            stack.append((temp, i))
        
        while stack:
            val = stack.pop()
            res[val[1]] = 0
        
        return res