"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = list()
        ends = list()
        for interval in intervals:
            starts.append(interval.start)
            ends.append(interval.end)
        ends.sort()
        starts.sort()
        
        i = j = count = sol = 0
        print(starts,ends)
        while i < len(intervals) and j < len(intervals):
            if starts[i] < ends[j]:
                count += 1
                i += 1
            else:
                count -= 1
                j += 1

            sol = max(sol, count)
        
        return sol

