class Solution:
    def countSubstrings(self, s: str) -> int:
        sol = 0

        def helper(i, j):
            curr = 0
            while i >= 0 and j < len(s) and s[i] == s[j]:
                curr += 1
                i -= 1
                j += 1

            return curr
    
        for i in range(len(s)):
            sol += helper(i, i) + helper(i, i + 1)
        
        return sol