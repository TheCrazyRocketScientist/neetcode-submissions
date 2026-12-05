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

            if not i and not j:
                curr_node = ListNode()

            else:

                if i:
                    val += i.val
                    curr_node = i
                    i = i.next
                if j:
                    val += j.val
                    curr_node = j
                    j = j.next
                

            carry = val//10
            val = val%10
            curr_node.val = val
            curr_node.next = None

            k.next = curr_node
            k = k.next
        

        return start.next

        