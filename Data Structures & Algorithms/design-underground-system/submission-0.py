class UndergroundSystem:
    def __init__(self):
        self.check_ins = {} # stores id -> (stationName, t)
        self.data = {} # stores (start, end) -> (total, count)

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        # if id not in self.check_ins:
        #     self.check_ins[id] = {}
        # self.check_ins[id][stationName] = t
        self.check_ins[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start, check_in_time = self.check_ins[id]
        if (start, stationName) not in self.data:
            self.data[(start, stationName)] = (0, 0)
        total, count = self.data[(start, stationName)]
        self.data[(start, stationName)] = (total + t - check_in_time, count + 1)

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total, count = self.data[(startStation, endStation)]
        return total / count
