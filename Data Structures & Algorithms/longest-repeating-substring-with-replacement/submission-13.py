class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = defaultdict(int)
        max_freq = 0
        max_len = 0
        left = 0

        for right in range(len(s)):
            freq[s[right]] += freq.get(s, 0) + 1

            if ((right-left+1) - max_freq) > k:
                freq[s[left]] -= 1
                left += 1
            
            max_freq = max(max_freq, freq[s[right]])
            max_len = max(max_len, right - left + 1)
        
        return max_freq + k
