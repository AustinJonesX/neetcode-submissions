class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        stack = []
        res = [0] * n

        for temp, i in enumerate(temperatures):
            while stack and temp > stack[-1][0]:
                val = stack.pop()
                res[int(val[1])] = i - val[1]
            stack.append((temp, i))
        
        while stack:
            val = stack.pop()
            res[val[1]] = 0
        
        return res