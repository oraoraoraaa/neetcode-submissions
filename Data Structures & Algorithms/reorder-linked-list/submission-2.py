# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return
        l1, slow, fast = head, head, head.next
        while fast and fast.next and slow.next:
            fast = fast.next.next
            slow = slow.next
        # [0, 1, 2], slow.next is 2, l1 = [0, 1], l2 = [2]
        # [0, 1, 2, 3], slow.next is 2, l1 = [0, 1], l2 = [2, 3]
        second = slow.next
        slow.next = None

        # reverse the second half
        curr, prev = second, None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        l2 = prev

        while l1 and l2:
            nxt_l1 = l1.next
            nxt_l2 = l2.next
            l1.next = l2
            l2.next = nxt_l1
            l1, l2 = nxt_l1, nxt_l2
