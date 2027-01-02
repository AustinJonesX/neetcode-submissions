class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1f = defaultdict(int)
        s2f = defaultdict(int)
        for c in s1:
            s1f[c] += 1
        
        for c in range(len(s1)):
            s2f[s2[c]] += 1

        if s1f == s2f:
            return True

        left = 0

        for right in range(len(s1), len(s2)):
            s2f[s2[left]] -= 1
            if s2f[s2[left]] == 0:
                del s2f[s2[left]]
            left += 1
            s2f[s2[right]] += 1

            if s1f == s2f:
                return True
        return False