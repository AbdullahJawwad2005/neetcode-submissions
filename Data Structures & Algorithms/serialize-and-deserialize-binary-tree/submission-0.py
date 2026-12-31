# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        # code to string while taking care of nulls
        # if we use a DFS approach, mark nulls then move onto next branch
        if not root:
            return ""
        def dfs(root):
            if root is None:
                return "None"
            start = str(root.val)
            start = start + "," + dfs(root.left)
            start = start + "," + dfs(root.right)
            return start
        
        return dfs(root)
        


        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None

        splitted = data.split(",")
        i = 0

        def dfs():
            nonlocal i

            val = splitted[i]
            i += 1

            if val == "None":
                return None

            node = TreeNode(int(val))
            node.left = dfs()
            node.right = dfs()

            return node

        return dfs()        
            








