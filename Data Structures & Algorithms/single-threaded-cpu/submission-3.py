class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:


        by_time = [[task[0],task[1],i] for i,task in enumerate(tasks)]
        by_time.sort()

        n = len(by_time)
        i = 0
        clock = 0

        res = []
        heap = []

        while i < n or heap:

            if not heap and by_time[i][0] > clock and i < n:
                clock = by_time[i][0]
            
            while i < n and by_time[i][0] <= clock:
                heapq.heappush(heap,(by_time[i][1],by_time[i][2]))
                i += 1
            
            if heap:
                p,idx = heapq.heappop(heap)
                res.append(idx)
                clock += p
        
        return res