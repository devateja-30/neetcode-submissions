class MinStack:

    def __init__(self):
        self.stack = list()
        self.min_val = float('inf')
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.min_val = min(self.min_val, val)
        return None 
        

    def pop(self) -> None:
        val = self.stack.pop()
        if val <= self.min_val:
            sorted_list = sorted(self.stack)
            # print("sorted_list",sorted_list)
            self.min_val = sorted_list[0] if sorted_list else float('inf')
        return None
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.min_val
        
