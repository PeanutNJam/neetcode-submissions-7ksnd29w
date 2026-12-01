"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        node_map = defaultdict(lambda: Node(0))
        node_map[None] = None

        curr = head
        while curr:
            node_map[curr].val = curr.val
            node_map[curr].random = node_map[curr.random]
            node_map[curr].next = node_map[curr.next]
            curr = curr.next

        return node_map[head]


