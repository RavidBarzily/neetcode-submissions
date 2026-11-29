class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        matrix.reverse()
        print(matrix)
        for i in range(len(matrix)):
            for j in range(0,i):
                temp = matrix[i][j]
                matrix[i][j] = matrix[j][i]
                matrix[j][i] = temp
                print(matrix)

                