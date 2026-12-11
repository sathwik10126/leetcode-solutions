class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        res=[]
        intervals.append(newInterval)
        intervals.sort()
        start=intervals[0][0]
        end=intervals[0][1]
        for i in range(1,len(intervals)):
            if intervals[i][0]<=end:
                end=max(end,intervals[i][1])
            else:
               res.append([start,end])
               start=intervals[i][0]
               end=intervals[i][1]
        res.append([start,end])
        
        return res
        
