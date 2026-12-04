# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        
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

    # ["1","2","None","None","3","4","5"]

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        i = 0
        data = data.split("#")

        def dfs():
            nonlocal i
            if data[i] == "$":
                i+=1
                return None

            val = int(data[i])
            i+=1
            left = dfs()
            right = dfs()
            node = TreeNode(val, left, right)

            return node

        return dfs()



