# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        curr = root
        q = [curr]
        res = []
        curr_list = []


        while q:
            new = []

            for n in q:
                new.append(n.val)
                if n.left:
                    curr_list.append(n.left)
                if n.right:
                    curr_list.append(n.right)
            
            res.append(new)
            q = curr_list
            new = []
            curr_list = []

        return res


        