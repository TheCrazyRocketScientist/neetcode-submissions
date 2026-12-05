# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        first,fast,slow = head,head,head

        prev = None
        nxt = None

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
                
        second = slow.next
        slow.next = None

        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt

        second = prev

        while first and second:

            next_first = first.next
            next_second = second.next

            first.next = second
            second.next = next_first

            first = next_first
            second = next_second
        

            
        




