class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq = defaultdict(int)

        for c in s1:
            freq[c] += 1
        
        left = 0

        for right in range(len(s2)):
            if s2[right] not in freq:
                if (left < right and (right - left) == 1):
                    left += 1
                    continue
                while left < right:
                    freq[s2[left]] += 1
                    left += 1
            if s2[right] in freq:
                freq[s2[right]] -= 1

            if not any(freq.values()):
                return True
        return False