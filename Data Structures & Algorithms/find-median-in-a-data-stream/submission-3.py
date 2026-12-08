import heapq
class MedianFinder:

    def __init__(self):
        self.min_heap = []
        self.max_heap = []
        

    def addNum(self, num: int) -> None:
        if not self.max_heap and not self.min_heap:
            heapq.heappush_max(self.max_heap, num)
            return
        
        if num >= self.max_heap[0]:
            heapq.heappush(self.min_heap, num)

            while len(self.max_heap) < (len(self.max_heap) + len(self.min_heap))// 2:
                heapq.heappush_max(self.max_heap, heapq.heappop(self.min_heap))

        else:
            heapq.heappush_max(self.max_heap, num)

            while len(self.max_heap) > (len(self.max_heap) + len(self.min_heap)) // 2:
                heapq.heappush(self.min_heap, heapq.heappop_max(self.max_heap))
            

    def findMedian(self) -> float:
        #print(self.min_heap, self.max_heap)
        
        if not self.min_heap:
            return self.max_heap[0]
        if (len(self.max_heap) + len(self.min_heap)) % 2 == 1:
            return self.min_heap[0]
        #print(self.min_heap[0], self.max_heap[0])
        return (self.min_heap[0] + self.max_heap[0]) / 2 

        