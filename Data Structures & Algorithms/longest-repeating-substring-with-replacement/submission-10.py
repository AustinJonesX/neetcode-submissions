class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = defaultdict(int)
        max_freq = 0
        left = 0

        for r in range(len(s)):
            freq[s[r]] += freq.get(s, 0) + 1

            if ((r-l+1) - max_freq) > k:
                freq[s[l]] -= 1
                l += 1
            
            max_freq = max(max_freq, freq[s[r]])
        
        return max_freq + k
