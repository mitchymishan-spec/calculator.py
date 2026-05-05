class stack:
    def __init__(self):
        self.items=[]
    def is_empty(self):
        return len(self.items)==0
    def push(self,item):
        self.items.append(item)
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        else:
            return "stack is empty"
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            return "stack is empty"
    def size (self):
        return len(self.items)
    
stack1=stack()
stack1.push(10)
stack1.push(20)
stack1.push(30)
stack1.pop
print(stack1.peek())