class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        # 1) iterate through the first row and col
        # store the info if there are 0s in the first rwo and col in two boolean variables
        # 2) if element i,j is ==0 set the elements in i,0 and 0,j to 0
        # 3) iterate trough the first row and col and set to 0 the col or row if they are equal to 0

        m = len(matrix)
        n = len(matrix[0])
        zeros_row = False
        zeros_col = False

        for i in range(m):
            if matrix[i][0] == 0:
                zeros_col = True
        
        for j in range(n):
            if matrix[0][j] == 0:
                zeros_row = True

        for i in range(1,m):
            for j in range(1,n):
                if matrix[i][j] == 0:
                    matrix[0][j] = 0
                    matrix[i][0] = 0

        for i in range(1,m):
            for j in range(1,n):
                if matrix[0][j] == 0 or matrix[i][0] == 0:
                    matrix[i][j] = 0
        
        if zeros_col:
            for i in range(m):
                matrix[i][0] = 0
        
        if zeros_row:
            for j in range(n):
                matrix[0][j] = 0

        