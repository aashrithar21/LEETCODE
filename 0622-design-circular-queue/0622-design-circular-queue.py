class MyCircularQueue(object):

    def __init__(self, k):
        self.k = k
        self.size = 0
        self.front = 0
        self.queue = [0] * k        

    def enQueue(self, value):
        if self.isFull():
            return False
        self.queue[(self.front + self.size ) % self.k] = value 
        self.size += 1
        return True
        
    def deQueue(self):
        if self.isEmpty():
            return False
        self.front = (self.front + 1 ) % self.k
        self.size -= 1
        return True
        
    def Front(self):
        if self.isEmpty():
            return -1
        return self.queue[self.front]
        

    def Rear(self):
        if self.isEmpty():
            return -1 
        return self.queue[(self.front + self.size - 1) % self.k]
              
    def isEmpty(self):
        if self.size == 0:
            return True
        return False


    def isFull(self):
        if self.size == self.k:
            return True
        return False
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()