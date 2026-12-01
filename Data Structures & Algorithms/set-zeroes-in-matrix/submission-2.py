class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        m = len(matrix)
        n = len(matrix[0])
        zeros_row = False
        zeros_col = False

        # Check if in the first row and in the first col there are 0s and store it into two boolean variables
        for i in range(m):
            if matrix[i][0] == 0:
                zeros_col = True
        
        for j in range(n):
            if matrix[0][j] == 0:
                zeros_row = True

        # check in the sub matrix there are 0s, if yes store a 0 in the corresponing first row and col
        for i in range(1,m):
            for j in range(1,n):
                if matrix[i][j] == 0:
                    matrix[0][j] = 0
                    matrix[i][0] = 0

        # for all the elements in the submatrix check if the lements in the first row and col are 0s, if yes set the current element to 0
        for i in range(1,m):
            for j in range(1,n):
                if matrix[0][j] == 0 or matrix[i][0] == 0:
                    matrix[i][j] = 0

        #If there were 0s in the fist row and col set all their elements to 0
        if zeros_col:
            for i in range(m):
                matrix[i][0] = 0
        
        if zeros_row:
            for j in range(n):
                matrix[0][j] = 0

        #MAIN TAKEAWAYS:
        # modify the input in place allaws to keep the space constant
        # avoid checking again all the elements by checking only the submatrix
        # store the 0s in the 1st row and col

        #TIME & SPACE COMPLEXITY
        # time: O(m*n)
        #space: O(1)

        