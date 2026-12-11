# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        def dfs(node, curr_depth):
            if not node:
                return curr_depth
            left_depth = dfs(node.left, curr_depth + 1)
            right_depth = dfs(node.right, curr_depth + 1)
            return max(left_depth, right_depth)

        return dfs(root, 0)
