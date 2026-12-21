# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeKLists(self, lists: list[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        dummy = ListNode(0)
        tail = dummy
        for i, head in enumerate(lists):
            if head:
                heapq.heappush(heap, (head.val, i, head))
        while heap:
            node = heapq.heappop(heap)
            idx, tail.next = node[1], node[2]
            if tail.next:
                tail = tail.next
            if tail and tail.next:
                heapq.heappush(heap, (tail.next.val, idx, tail.next))

        return dummy.next
