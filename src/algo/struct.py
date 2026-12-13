class Stack:
    def __init__(self):
        self.stack = []

    def push(self, el):
        self.stack.append(el)

    def pop(self):
        return self.stack.pop()

    def peek(self):
        if self.stack:
            return self.stack[-1]
        raise IndexError("IndexError")
        
    def __len__(self):
        return len(self.stack)
    
    def __bool__(self):
        return bool(self.stack) 
        
    