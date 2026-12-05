# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        curr = root
        q = [curr]
        res = []

        while q:
            new = []
            res.append(q[-1].val)

            for n in q:
                if n.left:
                    new.append(n.left)
                if n.right:
                    new.append(n.right)

            q = new
        
        return res
                
