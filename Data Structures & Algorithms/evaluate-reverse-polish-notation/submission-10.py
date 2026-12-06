class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for t in tokens:
            if t == '+':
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

                    stack.append(int(a / b))
            else:
                stack.append(int(t))
        return stack[-1]