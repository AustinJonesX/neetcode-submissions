class Solution:
    def isValid(self, s: str) -> bool:
        openP = []

        for c in s:
            if c == '(' or c == '{' or c == '[':
                openP.append(ord(c) + 1)
            else:
                if len(openP) == 0:
                    return False
                if openP.pop() != ord(c):
                    return False
        return True