# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        sz = 0
        curr = head
        while curr:
            curr = curr.next
            sz += 1
        # [0], 1, sz - n = 0
        # [0, 1, 2], n = 1, sz = 3, sz - n = 2
        if sz == 1:
            return None

        curr = head
        prev = None
        for _ in range(sz - n):
            if curr:  # this is always true, satisfying pylance
                prev = curr
                curr = curr.next
        # [0], 1, curr = 0, prev = None
        # [0, 1, 2], 1, curr = 2, prev = 1
        if not curr:
            raise RuntimeError("satisfying pylance, this will never trigger")
        if not prev:  # remove the first node
            return curr.next
        prev.next = curr.next
        return head
