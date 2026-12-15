class Solution:
    def countSubstrings(self, s: str) -> int:
        sol = 0

        def helper(i, j):
            if i < 0 or j == len(s) or s[i] != s[j]:
                return 0
            
            return 1 + helper(i - 1, j + 1)
    
        for i in range(len(s)):
            sol += helper(i, i) + helper(i, i + 1)
        
        return sol