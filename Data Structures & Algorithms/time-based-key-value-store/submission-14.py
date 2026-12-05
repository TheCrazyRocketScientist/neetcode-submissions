class TimeMap:

    def __init__(self):
        self.datastore = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.datastore[key].append((timestamp,value))

    def get(self, key: str, timestamp: int) -> str:


        l = 0
        r = len(self.datastore[key])-1
        print(self.datastore[key])
        res = ""


        while(l <= r):
            mid = (l+r)//2

            mid_timestamp,mid_val = self.datastore[key][mid]

            if(timestamp == mid_timestamp):
                return mid_val
            elif(timestamp > mid_timestamp):
                l = mid+1
                res = mid_val

            else:
                r = mid-1
        
        return res
