class MinStack:

    def __init__(self):
        self.stack = list()
        self.min_stack = list()
        self.min_val = float('inf')
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val<= self.min_val:
            self.min_val = val
            self.min_stack.append(val)
        return None 
        

    def pop(self) -> None:
        val = self.stack.pop()
        if val == self.min_val:
            self.min_stack.pop()
            self.min_val = self.min_stack[-1] if self.min_stack else float('inf')
        return None
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.min_val
        
