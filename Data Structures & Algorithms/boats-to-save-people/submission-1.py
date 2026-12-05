class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        res = 0
        i = 0
        j = len(people)-1
        while i <= j:
            if people[j] == limit:
                res += 1
                j -= 1
            elif people[i] + people[j] <= limit:
                res += 1
                i += 1
                j -= 1
            elif people[j] < limit:
                j -= 1
                res += 1
        return res