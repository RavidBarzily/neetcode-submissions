import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if len(stones) == 1:
            return stones[0]

        heapq.heapify_max(stones)
        for i in range(len(stones)):
            if len(stones) >= 2:
                s1 = heapq.heappop_max(stones)
                s2 = heapq.heappop_max(stones)
                if s1 != s2:
                    heapq.heappush_max(stones,s1 - s2)
        
        return stones[0] if stones else 0