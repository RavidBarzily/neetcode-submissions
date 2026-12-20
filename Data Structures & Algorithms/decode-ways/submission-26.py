class Solution:
    def numDecodings(self, s: str) -> int:
        nxt = 1
        nxt_nxt = 0
        
        for i in range(len(s) - 1, -1, -1):
            cur = 0

            if s[i] != '0':
                if 0 < int(s[i : i + 2]) < 27:
                    cur += nxt_nxt
                
                cur += nxt

            nxt_nxt = nxt
            nxt = cur

        return nxt