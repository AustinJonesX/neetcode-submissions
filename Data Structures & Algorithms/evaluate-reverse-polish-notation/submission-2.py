class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        total = 0

        for t in tokens:
            if t.isalpha:
                stack.append(t)
            elif t == '+':
                a = stack[-1]
                stack.pop()

                if stack:
                    b = stack[-1]
                    stack.pop()

                    total += a + b
                else:
                    total += a
            elif t == '-':
                a = stack[-1]
                stack.pop()

                if stack:
                    b = stack[-1]
                    stack.pop()

                    total += a - b
                else:
                    total -= a
            elif t == '*':
                a = stack[-1]
                stack.pop()

                if stack:
                    b = stack[-1]
                    stack.pop()

                    total += a * b
                else:
                    total *= a
            elif t == '/':
                a = stack[-1]
                stack.pop()

                if stack:
                    b = stack[-1]
                    stack.pop()

                    total += a / b
                else:
                    total /= a
            return total