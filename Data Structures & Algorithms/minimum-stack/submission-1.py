class MinStack:

    def __init__(self):
        # basically an array where you remove and add from the top
        # and find the min somehow, extra space to have a sorted array?
        #
        self.stack = []
        self.minstack = []

        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minstack:
            curr_min = min(self.minstack[-1], val)
            self.minstack.append(curr_min)
        else:
            self.minstack.append(val)
        

    def pop(self) -> None:
        self.stack.pop()
        self.minstack.pop()
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.minstack[-1]
        
