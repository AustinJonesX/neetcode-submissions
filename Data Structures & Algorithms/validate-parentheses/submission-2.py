class Solution:
    def isValid(self, s: str) -> bool:
        openP = []

        for i, c in s:
            if c == '(' or c == '{' or c == '[':
                openP.append(ord(c) + 1)
            else:
                if not openP:
                    return False
                if openP.pop() != ord(c):
                    return False
        return True