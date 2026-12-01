class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        #swap the cells not in the diagonal
        #reverse the result matrix per row
        l = len(matrix)
        for i in range(l):
            for j in range(i+1, l):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        for row in matrix:
            row.reverse()