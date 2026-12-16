class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        sol = 0
        intervals.sort()
        prev = intervals[0]

        for i in range(1 ,len(intervals)):
            #print(intervals)
            if intervals[i][0] < prev[1] or intervals[i][0] < prev[1] < intervals[i][1]:
                if intervals[i][1] <= prev[1]:
                    prev = intervals[i]
                
                sol += 1
    
            else:
                prev = intervals[i]
                
            
        return sol
