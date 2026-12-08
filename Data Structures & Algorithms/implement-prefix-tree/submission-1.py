class PrefixTree:

    def __init__(self):
        self.tree = TreeNode()        

    def insert(self, word: str) -> None:

        node = self.tree
        for c in word:
            if c not in node.children:
                node.children[c] = TreeNode()

            node = node.children[c]

        node.children[None] = None
                

    def search(self, word: str) -> bool:
        node = self.tree

        for c in word:
            if c not in node.children:
                return False
            node = node.children[c]
        print(node.children)
        # if not node.children:
        #     return True

        # return False
        return None in node.children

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
    


        
        