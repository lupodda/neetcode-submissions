class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        # store if in the first row and col we have 0s in two variables
        # in the submatrix check if the current element is a 0, if yes store a 0 in the first row and in the col
        # check in the submatrix if the corresoponding element in the first row or col is a 0 then modify it to 0
        # set the fisrt row and col if the two variables are true

        zeros_row = False
        zeros_col = False
        m = len(matrix)
        n = len(matrix[0])

        for i in range(m):
            if matrix[i][0] == 0:
                zeros_col = True

        for j in range(n):
            if matrix[0][j] == 0:
                zeros_row = True

        for i in range(1,m):
            for j in range(1,n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        for i in range(1,m):
            for j in range(1,n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0
        
        if zeros_col:
            for i in range(m):
                matrix[i][0] = 0

        if zeros_row:
            for j in range(n):
                matrix[0][j] = 0


