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
        arr = self.store[key]
        left = 0
        right = len(arr) -1 
        while left <= right:
            mid = (left + right) // 2
            value, time = arr[mid]
            if time <= timestamp:
                result = value
                left = mid + 1
            else:
                right = mid - 1
        return result

        
        
