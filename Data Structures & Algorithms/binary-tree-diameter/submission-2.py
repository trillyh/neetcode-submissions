# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        global_max = 0

        def dfs(node):
            nonlocal global_max

            if not node:
                return 0

            left = dfs(node.left)
            right = dfs(node.right)

            global_max = max(global_max, left + right)


            # here we just want to return the max depth, which is used by ancestor to figure out
            # the max diameter
            return max(left, right) + 1
        dfs(root)

        return global_max

