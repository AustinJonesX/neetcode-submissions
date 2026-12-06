class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) <= 1:
            return False
        
        stack = []
        bracket = {']':'[', '}' : '{', ')' : '('}

        for c in s:
            if c in bracket:
                if not stack or stack[-1] != bracket[c]:
                    return False
                stack.pop()
            else:
                stack.append(c)

            return True if not stack else False
                    