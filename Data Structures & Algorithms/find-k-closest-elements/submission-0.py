class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:

        def is_closer(a,b,x):

            if(abs(a-x) < abs(b-x)):
                return True
            elif (abs(a-x) == abs(b-x)) and a < b:
                return True
            return False

        q = deque()

        i = 0
        j = len(arr)-1

        while i <= j and j-i+1 != k:

            if is_closer(arr[i],arr[j],x):
                j -= 1
                print("Moving J")
            else:
                i += 1
                print("Moving i")

        print(i)
        print(j)
        return (arr[i:j+1])
        


