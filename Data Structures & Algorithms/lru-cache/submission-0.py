class Node:

    def __init__(self,key,val):
        self.prev = None
        self.next = None
        self.key = key
        self.val = val
    

class LRUCache:

    def __init__(self,capacity):
        self.cap = capacity
        self.cache = {}
        self.left = Node(-1,-1)
        self.right = Node(-1,-1)

        self.left.next = self.right
        self.right.prev = self.left
    
    def get(self,key):
        if key in self.cache:
            curr_node = self.cache[key]
            val = curr_node.val
            del self.cache[key]
            self.remove(curr_node)

            curr_node = Node(key,val)
            self.insert(curr_node)
            self.cache[key] = curr_node

            return val
        else:
            return -1

    def put(self,key,val):
        if key in self.cache:

            curr_node = self.cache[key]
            self.remove(curr_node)
            del self.cache[key]

            curr_node = Node(key,val)  
            self.cache[key] = curr_node
            self.insert(curr_node)

        else:
            if len(self.cache) == self.cap:

                curr_node = self.left.next
                del self.cache[curr_node.key]
                self.remove(curr_node)

            curr_node = Node(key,val)
            self.cache[key] = curr_node
            self.insert(curr_node)

    def insert(self,curr_node):
        head = self.right.prev
        head.next = curr_node
        curr_node.prev = head
        curr_node.next = self.right
        self.right.prev = curr_node
    
    def remove(self,curr_node):
        nxt = curr_node.next
        prev = curr_node.prev
        nxt.prev = prev
        prev.next = nxt


