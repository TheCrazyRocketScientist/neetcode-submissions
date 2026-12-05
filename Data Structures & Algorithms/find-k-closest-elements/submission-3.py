class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:

        def is_closer(a,b,x):

            if(abs(a-x) < abs(b-x)):
                return True
            elif (abs(a-x) == abs(b-x)) and a < b:
                return True
            return False

        if len(arr) == k:
            return arr

        i = 0
        j = len(arr)-1
        q = deque()
    

        while i <= j:
            start = (i+j)//2
            if arr[start] < x:
                i = start+1
            elif arr[start] > x:
                j = start-1
            else:
                break

        print(arr[start])

        if arr[start] != x:

            if start != len(arr)-1:
                if is_closer(arr[start],arr[start+1],x) == False:
                    start += 1
            elif start != 0:
                if is_closer(arr[start-1],arr[start],x) == True:
                    start -= 1

        print(arr[start])

        q.append(arr[start])
        i = start-1
        j = start+1

        while i >= 0  and j < len(arr) and len(q) != k:
            if(is_closer(arr[i],arr[j],x)):
                q.appendleft(arr[i])
                i -= 1
            else:
                q.append(arr[j])
                j += 1

        while len(q) != k:
            if i >= 0:
                q.appendleft(arr[i])
                i -= 1
            elif j < len(arr):
                q.append(arr[j])
                j += 1
        
        return list(q)     


