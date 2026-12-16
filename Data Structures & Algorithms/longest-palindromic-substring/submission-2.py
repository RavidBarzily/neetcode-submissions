class Solution:
    def longestPalindrome(self, s: str) -> str:
        best_l, best_r = 0, 0

        def expand(i, j):
            while i >= 0 and j < len(s) and s[i] == s[j]:
                i -= 1
                j += 1
            return i + 1, j - 1

        for k in range(len(s)):
            for i, j in ((k, k), (k, k + 1)):
                l, r = expand(i, j)
                if r - l > best_r - best_l:
                    best_l, best_r = l, r
        return s[best_l:best_r + 1]