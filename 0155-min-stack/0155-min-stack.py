class MinStack(object):

    def __init__(self):
        self.stack = []
        self.min = []
        

    def push(self, value):
        """
        :type value: int
        :rtype: None
        """
        self.stack.append(value)
        if not self.min:
            self.min.append(value)
        elif self.min and  value < self.min[-1]:
            self.min.append(value)
        else:
            self.min.append(self.min[-1])
        

    def pop(self):
        """
        :rtype: None
        """
        self.stack.pop()
        self.min.pop()
        

    def top(self):
        """
        :rtype: int
        """
        return self.stack[-1]
        

    def getMin(self):
        """
        :rtype: int
        """
        return self.min[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()