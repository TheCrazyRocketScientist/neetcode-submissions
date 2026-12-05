class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        i = 0
        j = len(people)-1
        res = 0
        while i <= j:
            if people[j] == limit:
                res += 1
                j -= 1
            elif people[i] == limit:
                res += 1
                i += 1
            elif people[i] + people[j] <= limit:
                res += 1
                i += 1
                j -= 1
            elif people[j] < limit:
                j -= 1
                res += 1
        return res
"""
5 1 4 2
1 2 4 5

1 3 2 3 2
1 2 2 3 3

"""