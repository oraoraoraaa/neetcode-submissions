# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(
        self, root: TreeNode, p: TreeNode, q: TreeNode
    ) -> TreeNode:
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if node.val == p.val or node.val == q.val:
                return node
            if max(p.val, q.val) < node.val:  # both smaller, must in the left branch
                if node.left:  # pylance
                    queue.append(
                        node.left
                    )  # p and q are guaranteed existing in the tree. node.left must not be None.
            elif min(p.val, q.val) > node.val:
                if node.right:
                    queue.append(node.right)
            else:  # p and q in different branch. return immediately
                return node
        raise RuntimeError("function not returned")
