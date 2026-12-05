# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        i = l1
        j = l2
        carry = 0

        k = ListNode(-1)
        start = k

        while i or j or carry:
            val = carry
            if i:
                val += i.val
                i = i.next
            if j:
                val += j.val
                j = j.next
            
            carry = val//10
            val = val%10

            k.next = ListNode(val)
            k = k.next
        
        return start.next

        