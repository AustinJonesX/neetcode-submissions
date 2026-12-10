### Brute Force Solution ###

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0

        for i in range(len(heights)):
            maxArea = max(maxArea, heights[i])
            for j in range(i+1, len(heights)):
                height = min(heights[i], heights[j])
                
                if heights[j] == 0:
                    break
                
                maxArea = max(maxArea, height * (j - i + 1))
        
        return maxArea
