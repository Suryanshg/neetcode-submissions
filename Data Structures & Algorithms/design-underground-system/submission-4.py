class UndergroundSystem:
    def __init__(self):
        self.check_ins = {} # id -> (start, t)
        self.data = {} # (start, end) -> (total, count)

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.check_ins[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start, start_time = self.check_ins.pop(id)

        if (start, stationName) not in self.data:
            self.data[(start, stationName)] = (0, 0)

        total, count = self.data[(start, stationName)]
        self.data[(start, stationName)] = (total + (t - start_time), count + 1)

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total, count = self.data[(startStation, endStation)]
        return total / count