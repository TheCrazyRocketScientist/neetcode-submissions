# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        curr = head
        len_list = 0

        while curr:

            len_list += 1
            curr = curr.next

        target = len_list-n+1

        curr = head
        prev = None
        i = 0

        while curr:
            i += 1
            nxt = curr.next
            if i == target:
                if prev:
                    prev.next = nxt
                else:
                    head = nxt
            prev = curr
            curr = curr.next

        return head

        