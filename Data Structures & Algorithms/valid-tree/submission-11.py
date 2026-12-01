from collections import defaultdict, deque
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        
        adj = defaultdict(list)
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        q = deque()
        visited = set()
        q.append(0)
        visited.add(0)
        while q:
            curr = q.popleft()
            for node in adj[curr]:
                if node not in visited:
                    visited.add(node)
                    q.append(node)

                    
        return len(visited) == n
            