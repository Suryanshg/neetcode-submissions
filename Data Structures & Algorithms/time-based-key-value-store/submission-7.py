class TimeMap:

    def __init__(self):
        self.data = {} # key -> [(timestamp, value)]

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.data:
            self.data[key] = []
        self.data[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.data:
            return ""
        
        all_values = self.data[key]

        result = ""
        l = 0
        r = len(all_values) - 1
        while l <= r:
            mid = (l + r) // 2
            if all_values[mid][0] <= timestamp:
                result = all_values[mid][1]
                l = mid + 1
            else:
                r = mid - 1
        return result
