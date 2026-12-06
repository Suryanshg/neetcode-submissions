class MedianFinder:

    def __init__(self):
        self.first = [] # Max Heap
        self.last = [] # Min Heap
        

    def addNum(self, num: int) -> None:
        if self.last and num > self.last[0]:
            heapq.heappush(self.last, num)
        else:
            heapq.heappush(self.first, -num)

        # Rebalance if needed
        if abs(len(self.first) - len(self.last)) > 1:
            if len(self.first) > len(self.last):
                heapq.heappush(self.last, -heapq.heappop(self.first))
            else:
                heapq.heappush(self.first, -heapq.heappop(self.last)) 
        
        # print(self.first, self.last)

    def findMedian(self) -> float:
        if len(self.first) > len(self.last):
            return -self.first[0]
        elif len(self.first) < len(self.last):
            return self.last[0]
        else:
            return (self.last[0] - self.first[0]) / 2
        
        