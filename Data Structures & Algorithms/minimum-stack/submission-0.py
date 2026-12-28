class MinStack:

    def __init__(self):
        self.stack = []
        self.mins = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)

        if self.mins:
            if self.mins[-1] > val:
                self.mins.append(val)
            else:
                self.mins.append(self.mins[-1])
        else:
            self.mins.append(val)        


    def pop(self) -> None:
        if self.stack:
            self.stack.pop()
            self.mins.pop()

    def top(self) -> int:
        if self.stack:
            return self.stack[-1]

    def getMin(self) -> int:
        if self.mins:
            return self.mins[-1]
