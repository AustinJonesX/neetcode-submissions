class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        subset = set()
        l, r = 0, 1
        maxSubstr = 1

        if len(s) <= 1:
            return len(s)
        
        subset.add(s[0])

        while r < len(s):
            if s[r] in subset:
                maxSubstr = max(maxSubstr, len(subset))
                while s[r] in subset and l < r:
                    subset.discard(s[l])
                    l += 1
                subset.discard(s[r])
            subset.add(s[r])
            r += 1
        
        maxSubstr = max(maxSubstr, len(subset))
        return maxSubstr
