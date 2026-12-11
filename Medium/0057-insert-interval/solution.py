class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        res=[]
        new_start=newInterval[0]
        new_end=newInterval[1]
        i=0
        while i<len(intervals) and intervals[i][1]<new_start:
            res.append(intervals[i])
            i+=1
        
        start=new_start
        end=new_end
        while i<len(intervals):
            if end>=intervals[i][0]:
                start=min(start,intervals[i][0])
                end=max(end,intervals[i][1])
            else:
                break
            i+=1
    
        res.append([start,end])
        while i<len(intervals):
            res.append(intervals[i])
            i+=1

        
        return res
            
