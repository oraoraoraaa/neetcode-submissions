# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        max_depth = 1
        curr = 1
        stack = [(root, 1)]
        while stack:
            curr = stack.pop()
            node, curr_depth = curr[0], curr[1]
            if node.left or node.right:
                curr_depth += 1
            if node.left:
                stack.append((node.left, curr_depth))
            if node.right:
                stack.append((node.right, curr_depth))
            max_depth = max(max_depth, curr_depth)
        return max_depth
