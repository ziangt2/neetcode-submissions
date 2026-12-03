class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result = []

        for i in range(len(intervals)):
            start, end = intervals[i]

            if end < newInterval[0]:
                # 当前区间在左边
                result.append(intervals[i])
                #result.append(newInterval)

            elif start > newInterval[1]:
                # 当前区间在右边
                # 添加新区间
                # 添加所有剩余区间
                # return result
                result.append(newInterval)
                return result + intervals[i:]

            else:
                # 合并两个区间
                left = min(start, newInterval[0])
                right = max(end, newInterval[1])
                newInterval = [left, right]

        result.append(newInterval)
        return result