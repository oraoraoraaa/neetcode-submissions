class Solution:
    def lowestCommonAncestor(
        self, root: TreeNode, p: TreeNode, q: TreeNode
    ) -> TreeNode:
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if max(p.val, q.val) < node.val:  # both smaller, must in the left branch
                if node.left:  # pylance
                    queue.append(
                        node.left
                    )  # p and q are guaranteed to exist in the tree. node.left must not be None.
            elif min(p.val, q.val) > node.val:
                if node.right:
                    queue.append(node.right)
            else:  # p and q in different branch, or equal to node.val. return immediately
                return node
        raise RuntimeError("function not returned")
