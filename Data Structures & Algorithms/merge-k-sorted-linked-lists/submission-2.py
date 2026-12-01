# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None

        while len(lists) > 1:
            mergedList = []
            for i in range(0, len(lists), 2):
                first = lists[i]
                second = lists[i + 1] if i + 1 < len(lists) else None
                combined = self.combine(first, second)
                mergedList.append(combined)
            lists = mergedList

        return lists[0]





    def combine(self, node1, node2):
            dummy = ListNode(0)
            curr = dummy
            while node1 and node2:
                if node1.val > node2.val:
                    curr.next = node2
                    node2 = node2.next
                    curr = curr.next
                else:
                    curr.next = node1
                    node1 = node1.next
                    curr = curr.next

            while node1:
                curr.next = node1
                node1 = node1.next
                curr = curr.next

            while node2:
                curr.next = node2
                node2 = node2.next
                curr = curr.next
            
            return dummy.next






        



