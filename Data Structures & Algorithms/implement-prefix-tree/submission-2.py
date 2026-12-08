class PrefixTree:

    def __init__(self):
        self.tree = TreeNode()        

    def insert(self, word: str) -> None:

        node = self.tree
        for c in word:
            if c not in node.children:
                node.children[c] = TreeNode()

            node = node.children[c]

        node.end = True
                

    def search(self, word: str) -> bool:
        node = self.tree

        for c in word:
            if c not in node.children:
                return False
            node = node.children[c]

        return node.end

    def startsWith(self, prefix: str) -> bool:
        node = self.tree

        for c in prefix:
            if c not in node.children:
                return False
            node = node.children[c]
        
        return True

class TreeNode:
    def __init__(self):
        self.children = {} # children is an hashmap with letter:node
        self.end = False
    


        
        