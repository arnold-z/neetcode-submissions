class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.minStack) == 0 or val <= self.minStack[len(self.minStack) - 1]:
            self.minStack.append(val)

    def pop(self) -> None:
        # check if popped element was minVal
        if self.top() == self.minStack[len(self.minStack) - 1]:
            self.minStack.pop()
        self.stack.pop()

    def top(self) -> int:
        return self.stack[len(self.stack) - 1]

    def getMin(self) -> int:
        return self.minStack[len(self.minStack) - 1]
