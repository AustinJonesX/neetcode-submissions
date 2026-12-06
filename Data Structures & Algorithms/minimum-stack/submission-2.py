class MinStack:

    def __init__(self):
        stack = []
        min_val = math.inf

    def push(self, val: int) -> None:
        min_val = min(math.inf, val)
        stack.append((val, min_val))

    def pop(self) -> None:
        stack.pop()

    def top(self) -> int:
        return stack[-1][0]

    def getMin(self) -> int:
        return stack[-1][1]
