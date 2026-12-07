# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        queue = deque()
        queue.append(root)

        left, right = (p,q) if p.val < q.val else (q,p)

        res = -101
        while queue:
            node = queue.popleft()

            if left.val < node.val and node.val < right.val:
                return node

            elif left.val == node.val or right.val == node.val:
                return node

            if node.left and node.val > right.val :
                queue.append(node.left)

            if node.right and node.val < left.val:
                queue.append(node.right)

        return res
            

