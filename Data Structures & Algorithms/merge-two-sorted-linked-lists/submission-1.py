# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        dummy = ListNode()
        curr = dummy

        i = list1
        j = list2
        
        while i and j:
            if i.val <= j.val:
                curr.next = i
                i = i.next
            else:
                curr.next = j
                j = j.next

            curr = curr.next
        
        if j:
            while j:
                curr.next = j
                curr = curr.next
                j = j.next
        if i:
            while i:
                curr.next = i
                curr = curr.next
                i = i.next
        
        return dummy.next
