class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.store:
            self.store[key].append((value, timestamp))
        else:
            self.store[key] = [(value, timestamp)]

    def get(self, key: str, timestamp: int) -> str:
        result = ""
        if key not in self.store:
            return result
        for value, time in self.store[key]:
            if time <= timestamp:
                result = value
            else:
                return result
        return result
