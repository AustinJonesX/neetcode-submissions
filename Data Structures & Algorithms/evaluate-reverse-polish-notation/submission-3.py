class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for t in tokens:
            if t.isalpha:
                stack.append(t)
            elif t == '+':
                a = stack[-1]
                stack.pop()

                if stack:
                    b = stack[-1]
                    stack.pop()

                    stack.append(a + b)
            elif t == '-':
                a = stack[-1]
                stack.pop()

                if stack:
                    b = stack[-1]
                    stack.pop()

                    stack.append(a - b)
            elif t == '*':
                a = stack[-1]
                stack.pop()

                if stack:
                    b = stack[-1]
                    stack.pop()

                    stack.append(a * b)
            elif t == '/':
                a = stack[-1]
                stack.pop()

                if stack:
                    b = stack[-1]
                    stack.pop()

                    stack.append(a / b)
            return stack[-1]