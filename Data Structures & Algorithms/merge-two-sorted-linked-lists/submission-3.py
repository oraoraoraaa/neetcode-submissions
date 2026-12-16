class Solution:
    def mergeTwoLists(
        self, list1: Optional[ListNode], list2: Optional[ListNode]
    ) -> Optional[ListNode]:
        dummy = ListNode()
        prev = dummy

        curr_1 = list1
        curr_2 = list2
        while curr_1 and curr_2:
            if curr_1.val <= curr_2.val:
                prev.next = curr_1
                prev = curr_1
                curr_1 = curr_1.next
            else:
                prev.next = curr_2
                prev = curr_2
                tmp = curr_2.next
                curr_2.next = curr_1
                curr_2 = tmp
        if curr_1:
            prev.next = curr_1
        if curr_2:
            prev.next = curr_2
        return dummy.next
