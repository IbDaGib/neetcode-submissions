class MinStack:

    def __init__(self):
        self.stack = []
        self.min = 0

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append(0)
            self.min = val
        else:
            self.stack.append(val - self.min)
            if val < self.min:
                self.min = val
        

    def pop(self) -> None:
        pop = self.stack.pop()
        if pop < 0:
            self.min -= pop
        

    def top(self) -> int:
        top = self.stack[-1]
        if top < 0:
            return self.min
        return self.min + top
        

    def getMin(self) -> int:
        return self.min
        
