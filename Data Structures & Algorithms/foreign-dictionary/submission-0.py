from collections import defaultdict, deque

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        children = defaultdict(set)
        parents = {ch: set() for word in words for ch in word}
        for i in range(1, len(words)):
            n = min(len(words[i - 1]), len(words[i]))
            flag = 0
            for j in range(n):
                if words[i - 1][j] != words[i][j]:
                    parents[words[i][j]].add(words[i - 1][j])
                    children[words[i - 1][j]].add(words[i][j])
                    flag = 1
                    break

            if flag == 0 and len(words[i - 1]) > len(words[i]):
                return ""
        
        size = len(parents) 
        q = deque()
        sol = ""

        for ch in parents:
            if not parents[ch]:
                q.append(ch)
        
        while q:
            ch = q.popleft()
            sol += ch
        
            for child in children[ch]:
                parents[child].remove(ch)
                if not parents[child]:
                    q.append(child)
                

        if len(sol) != size:
            return ""
        
        return sol
            