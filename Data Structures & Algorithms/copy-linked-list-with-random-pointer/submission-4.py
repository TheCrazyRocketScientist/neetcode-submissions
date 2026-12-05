"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        dummy = Node(-1)
        start = dummy

        while head:

            start.next = head
            node_copy = Node(head.val)

            head = head.next
            start.next.next = node_copy
            start = start.next.next
        
        start.next = None

        head = dummy.next

        if head:
            copy = head.next

        while head:
            if head.random:
                copy.random = head.random.next
            else:
                copy.random = None
            
            head = head.next.next
            if head:
                copy = head.next
            else:
                copy = None
        
        head = dummy.next
        if head:
            copy = head.next
        else:
            copy = None
        
        start = copy


        while head:
            head.next = head.next.next
            head = head.next

            if head:
                copy.next = head.next
            else:
                copy.next = None

            copy = copy.next 

        return start