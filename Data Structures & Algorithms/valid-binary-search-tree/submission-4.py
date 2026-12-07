# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:

        def dfs(node, lower, upper):
            if not node:
                return True

            left = dfs(node.left, lower, node.val)
            right = dfs(node.right, node.val, upper)

            valid = (lower < node.val and node.val < upper)

            return valid & left & right

        return dfs(root, -math.inf, math.inf)

        





        