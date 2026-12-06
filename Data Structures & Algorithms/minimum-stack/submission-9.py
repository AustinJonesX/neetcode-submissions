class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        if not sekf.stack:
            self.append(val, val)
        else:
            self.stack.append((val, min(stack[-1][1], val)))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]
