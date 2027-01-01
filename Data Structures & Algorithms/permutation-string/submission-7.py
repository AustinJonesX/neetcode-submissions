class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        freq1 = Counter(s1)
        freq2 = Counter(s2[:len(s1)])
        
        if freq1 == freq2:
            return True
            
        for right in range(len(s1), len(s2)):
            freq2[s2[right]] += 1
            left_char = s2[right - len(s1)]
            freq2[left_char] -= 1
            if freq2[left_char] == 0:
                del freq2[left_char]
                
            if freq1 == freq2:
                return True
                
        return False