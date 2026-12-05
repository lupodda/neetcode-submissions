# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        #create dfs to visit the tree and convert it to a list of strings
        #return output
        output = []
        def dfs(node):
            if not node:
                output.append("$")
                return
            output.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        
        dfs(root)
        return "#".join(output)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        # create a dfs that starts from the beginning of the list and creates the tree node,
        # call the dfs on theleft and right subtrees
        i = 0
        data = data.split("#")
        def dfs():
            nonlocal i
            if data[i] == "$":
                i+=1
                return None

            node = TreeNode(int(data[i]))
            i+=1
            node.left = dfs()
            node.right = dfs()
            return node

        return dfs()


        
