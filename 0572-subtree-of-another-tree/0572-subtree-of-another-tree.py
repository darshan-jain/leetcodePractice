# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if subRoot is None:
            return True
        if root is None:
            return False

        def sameTree(p,q):
            if p is None or q is None:
                return p==q
            return p.val==q.val and sameTree(p.left, q.left) and sameTree(p.right, q.right)
        
        if sameTree(root, subRoot):
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        