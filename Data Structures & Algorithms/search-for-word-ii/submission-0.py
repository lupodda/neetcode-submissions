class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # build a trie from the words list
        # we iterate through all the cells in the board and we check if there is a word starting with that char in the trie
        # if yes we continue, if not we skip that char and we continue exploring the board
        m = len(board)
        n = len(board[0])
        res = []
        directions = [(-1,0),(0,1),(1,0),(0,-1)]

        def is_within_bounds(r,c):
            return 0<=r<m and 0<=c<n

        def dfs(r,c, node):
            current = board[r][c]

            if current not in node.children:
                return

            child_node = node.children[current]

            if child_node.end:
                res.append(child_node.word)
                child_node.word = None
                child_node.end = False
            
            board[r][c] = "$"

            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if is_within_bounds(nr,nc) and board[nr][nc] != "$":
                    dfs(nr,nc, child_node)
            
            board[r][c] = current

        root = TreeNode()

        for word in words:
            node = root
            for c in word:
                if c not in node.children:
                    node.children[c] = TreeNode()
                node = node.children[c]
            node.end = True
            node.word = word
        
        for r in range(m):
            for c in range(n):
                dfs(r,c, root)

        return res



class TreeNode:
    def __init__(self):
        self.children = {}
        self.end = False
        self.word = None
