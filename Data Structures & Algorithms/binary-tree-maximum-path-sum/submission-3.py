# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # max sum between connected nodes one node is also an option
        # how to approach this? I have no clue honestly, maybe at every point sum some? but that still doesnt work
        # try every possible combination and filter? nah
        # add up together if its positive? possibly. what we can do is go back over it and if its positive then connect
        # so basically tree traversal and only return when positive and record that value and give the max

        maximum = float("-inf")

        def dfs(root):
            nonlocal maximum

            if root is None:
                return 0
            
            left = dfs(root.left)
            right = dfs(root.right)

            total = root.val + left + right
            if total > maximum:
                maximum = total
            
            
    
            return max(0, root.val + max(left, right))
    
        dfs(root)

        return maximum