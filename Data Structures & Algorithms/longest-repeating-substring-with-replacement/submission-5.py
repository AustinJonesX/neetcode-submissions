class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        free = k
        count = 0
        maxCount = 0
        l = 0
        unique = set()
        unique.add(s[0])

        for r in range(len(s)):
            if free == 0 and s[r] not in unique:
                free = k
                count = 0
                unique.clear()
                unique.add(s[r])

                while free > 0 and l < r:
                    if s[l] not in unique:
                        free -= 1
                    count += 1
                    l += 1
            
            if s[r] not in unique:
                free -= 1
            
            count += 1
            maxCount = max(maxCount, count)
        return maxCount