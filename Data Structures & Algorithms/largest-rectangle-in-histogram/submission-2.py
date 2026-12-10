### Brute Force Solution ###

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        maxArea = 0

        for i in range(n):
            height = heights[i]

            rightMost = i + 1
            while rightMost < n and height[rightMost] >= height:
                rightMost += 1
            
            leftMost = i
            while leftMost >= 0 and heigt[leftMost] >= height:
                leftMost -= 1
            
            rightMost -= 1
            leftMost += 1
            maxArea = max(maxArea, height * (rightMost - leftMost + 1))

        return maxArea