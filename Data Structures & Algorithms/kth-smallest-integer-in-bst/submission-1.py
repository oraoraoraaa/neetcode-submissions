# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        if not root:
            raise ValueError("root cannot be None")
        stack = [root]
        # finding the left most leaf and track the path
        while True:
            node = stack[-1]
            if not node.left:
                break
            stack.append(node.left)

        count = 1
        while stack:
            node = stack.pop()
            if count == k:
                return node.val
            if node.right:
                stack.append(node.right)
                while True:
                    curr = stack[-1]
                    if not curr.left:
                        break
                    stack.append(curr.left)
            count += 1

        raise ValueError("k cannot be greater than the number of nodes in the BST")
