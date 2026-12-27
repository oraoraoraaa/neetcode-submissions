# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        if not (p and q):
            return False
        queue_p, queue_q = deque([p]), deque([q])
        while queue_p and queue_q:
            node_p = queue_p.popleft()
            node_q = queue_q.popleft()
            if node_p.val != node_q.val:
                return False
            if node_p.left:
                if node_q.left is None or node_p.left.val != node_q.left.val:
                    return False
                queue_p.append(node_p.left)
                queue_q.append(node_q.left)
            else:
                if node_q.left:
                    return False
            if node_p.right:
                if node_q.right is None or node_p.right.val != node_q.right.val:
                    return False
                queue_p.append(node_p.right)
                queue_q.append(node_q.right)
            else:
                if node_q.right:
                    return False
        return not (bool(queue_q) or bool(queue_p))
