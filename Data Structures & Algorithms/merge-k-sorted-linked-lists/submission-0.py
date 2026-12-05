# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        heap = []
        start = ListNode(-1)
        res = start

        for index,lst in enumerate(lists):
            heapq.heappush(heap,(lst.val,index,lst))
        
        while heap:
            val,index,lst = heapq.heappop(heap)
            res.next = ListNode(val)
            res = res.next
            if lst.next:
                lst = lst.next
                heapq.heappush(heap,(lst.val,index,lst))
        
        return start.next

