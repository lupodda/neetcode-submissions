class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        m = len(matrix)
        n = len(matrix[0])

        up= 0
        bottom = m
        left = 0
        right = n

        res = []


        while left < right and up < bottom:

            for j in range(left, right):
                res.append(matrix[up][j])
            up+=1

            for i in range(up, bottom):
                res.append(matrix[i][right-1])
            right-=1

            if up < bottom:
                for j in range(right-1, left-1, -1):
                    res.append(matrix[bottom-1][j])
                bottom -=1

            if left < right:
                for i in range(bottom-1, up-1, -1):
                    res.append(matrix[i][left])
                left+=1

        return res
