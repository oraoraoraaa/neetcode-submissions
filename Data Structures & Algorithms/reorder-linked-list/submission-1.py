# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head
        l1 = head
        while slow and fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        # reverse the second half
        curr = slow
        prev = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        # slow doesn't change, still the mid point
        # 0->1->2->3 to 0->1->2<-3
        # 0->1->2 to 0->1<-2
        # left half starts from the head (l1), right half starts from the tail (prev).
        # stop when either pointer is slow because mid point is always the last node

        # reconstruct one by one
        l2 = prev
        while (l1 and l2) and (l1 is not slow and l2 is not slow):
            nxt_l1 = l1.next
            nxt_l2 = l2.next
            l1.next = l2
            l2.next = nxt_l1
            l1 = nxt_l1
            l2 = nxt_l2