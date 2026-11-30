from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        window = dict()
        left = 0
        sol = ""
        count = 0
        while left < len(s) and s[left] not in need:
            left += 1

        for right in range(left, len(s)):
            window[s[right]] = window.get(s[right], 0) + 1
            if s[right] in need and need[s[right]] >= window[s[right]]:
                count += 1
            while left < right and (s[left] not in need or (s[left] in window and window[s[left]] > need[s[left]])):
                if s[left] in need and s[left] in window and need[s[left]] == window[s[left]]:
                    count -= 1
                window[s[left]] = window.get(s[left], 0) - 1
                if window[s[left]] == 0:
                    del window[s[left]]
                left += 1
            print(count)
            if count == len(t):
                if not sol or right - left + 1 < len(sol):
                    sol = s[left : right + 1]
            
        return sol