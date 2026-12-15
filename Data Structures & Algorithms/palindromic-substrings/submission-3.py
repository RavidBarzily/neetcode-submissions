class Solution:
    def countSubstrings(self, s):
        t = "#" + "#".join(s) + "#"
        p = [0] * len(t)
        c = r = 0

        for i in range(len(t)):
            if i < r:
                m = 2 * c - i
                p[i] = min(p[m], r - i)
            while i - p[i] - 1 >= 0 and i + p[i] + 1 < len(t) and t[i - p[i] - 1] == t[i + p[i] + 1]:
                p[i] += 1
            if i + p[i] > r:
                c = i
                r = i + p[i]

        return sum((x + 1) // 2 for x in p)
