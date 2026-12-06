class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for t in token:
            if t in {'+', '-', '*', "/"}:
                b = stack.pop()
                a = stack.pop()

                if t is '+':
                    stack.append(a + b)
                elif t is '-':
                    stack.append(a - b)
                elif t is '*':
                    stack.append(a * b)
                elif t is '/':
                    stack.append(int(a / b))
            else:
                stack.append(int(t))
        return stack[-1]