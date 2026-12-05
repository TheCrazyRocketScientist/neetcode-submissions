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
        deep_copy = {}
        dummy = Node(-1)
        start = dummy

        while head:

            if head not in deep_copy:
                deep_copy[head] = Node(head.val)

            start.next = deep_copy[head]
            start = start.next

            if head.random:
                if head.random not in deep_copy:
                    deep_copy[head.random] = Node(head.random.val)
                deep_copy[head].random = deep_copy[head.random]
            else:
                start.random = None

            head = head.next
        
        return dummy.next