class UndergroundSystem:
    def __init__(self):
        self.check_ins = {} # id = (origin, t)
        self.data = {} # (start, end) -> (total, count)

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.check_ins[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        origin, start_time = self.check_ins[id]

        if not (origin, stationName) in self.data:
            self.data[(origin, stationName)] = (0, 0)
        total, count = self.data[(origin, stationName)]
        self.data[(origin, stationName)] = (total + (t - start_time), count + 1)

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total, count = self.data[(startStation, endStation)]
        return total / count
