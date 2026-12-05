from collections import OrderedDict

class LRUCache:
    
    def __init__(self,capacity):
        self.cap = capacity
        self.cache = OrderedDict()
    
    def get(self,key):
        if key in self.cache:
            self.cache.move_to_end(key)
            return self.cache[key]
        else:
            return -1
    
    def put(self,key,val):

        if len(self.cache) == self.cap and key not in self.cache:
            self.cache.popitem(last=False)
        
        self.cache[key] = val
        self.cache.move_to_end(key)

