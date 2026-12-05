class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:

        def all_turns(curr):
            res = set()
            for p in range(4):
                mod = 10**p
                digit = (curr // mod) % 10
                removed = curr - (digit * mod)
                up = removed + ((digit + 1) % 10 * mod)
                down = removed + ((digit - 1) % 10 * mod)
                res.add(up)
                res.add(down)
            return res
        

        for i in range(len(deadends)):
            deadends[i] = int(deadends[i])
        
        deadends = set(deadends)
        target = int(target)

        test = (target,deadends,all_turns(target))
        print(test)

        if deadends == all_turns(target) or 0 in deadends:
            return -1

        turns = 0

        visited = set()
        q = deque()

        q.append(0)
        visited.add(0)

        while q:

            for _ in range(len(q)):

                node = q.popleft()

                if node == target:
                    return turns

                nbrs = all_turns(node)

                for n in nbrs:
                    if n not in deadends and n not in visited:
                        visited.add(n)
                        q.append(n)
            turns += 1

        return turns
            



                




