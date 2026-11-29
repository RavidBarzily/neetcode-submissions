class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        m = len(matrix)
        n = len(matrix[0])
        total = m * n
        sol = []
        i = 0
        while len(sol) < total:

            for j in range(i, n - i):
                sol.append(matrix[i][j])

            for r in range(i + 1, m - i):
                sol.append(matrix[r][n - 1 - i])
            
            if len(sol) < total:
                for j in range(n - 2 - i, i - 1, -1):
                    sol.append(matrix[m - 1 - i][j])

            if len(sol) < total:
                for r in range(m - 2 - i, i, -1):
                    sol.append(matrix[r][i])
            i += 1
        return sol
