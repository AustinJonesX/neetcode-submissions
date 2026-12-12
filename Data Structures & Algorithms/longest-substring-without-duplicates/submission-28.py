class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        subset = set()
        l = 0
        maxSubstr = 0

        for r in range(len(s)):
            while s[r] in subset:
                subset.discard(s[l])
                l += 1
            subset.add(s[r])
            maxSubstr = max(maxSubstr, r - l + 1)
            r += 1        
        return maxSubstr
