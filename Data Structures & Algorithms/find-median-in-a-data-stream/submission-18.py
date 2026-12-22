class MedianFinder:

    def __init__(self):
        self.first = [] # max heap
        self.second = [] # min heap

    def addNum(self, num: int) -> None:
        if not self.second or num > self.second[0]:
            heapq.heappush(self.second, num)
        else:
            heapq.heappush(self.first, -num)

        # Rebalance if needed
        if len(self.second) - len(self.first) > 1:
            heapq.heappush(self.first, -heapq.heappop(self.second))
        elif len(self.first) - len(self.second) > 1:
            heapq.heappush(self.second, -heapq.heappop(self.first))

    def findMedian(self) -> float:
        if len(self.first) == len(self.second):
            return (self.second[0] - self.first[0]) / 2
        elif len(self.first) > len(self.second):
            return -self.first[0]
        else:
            return self.second[0]
        