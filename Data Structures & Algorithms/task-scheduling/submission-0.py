class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        counts = Counter(tasks)
        clock = 0

        heap = [-1*v for k,v in counts.items()]
        heapq.heapify(heap)

        task_queue = deque()

        while heap or task_queue:
            if not heap and task_queue:
                clock = max(clock,task_queue[0][0])
            else:
                clock += 1

            if task_queue and task_queue[0][0] <= clock:
                _,curr = task_queue.popleft()
                heapq.heappush(heap,curr)

            if heap:
                curr = heapq.heappop(heap)

                if curr+1 != 0:
                    task = clock+n+1,curr+1
                    task_queue.append(task)
        
        return clock
