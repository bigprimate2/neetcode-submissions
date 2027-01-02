class Node:
    #Doubly Linked List Node for LRU AND MRU
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        #Left pointer and right pointer
        self.left, self.right = Node(0, 0), Node(0, 0)

        #Edge case maxxing in thhe case of empty nodes
        self.left.next, self.right.prev = self.right, self.left
    
    def insert(self, node):
        #Update the MRU and insert the node at the most right side
        prev, nxt = self.right.prev, self.right
        prev.next = nxt.prev = node
        #Link back the node, cz doubly linked list
        node.next = nxt
        node.prev = prev
    
    def remove(self, node):
        # prev -> node -> next  -->  prev -> next
        prev, nxt = node.prev, node.next
        prev.next = nxt
        nxt.prev = prev

    def get(self, key: int) -> int:
        if key in self.cache:
            #Remove and insert to move the MRU
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            #Duplicates!
            self.remove(self.cache[key])

        #Add the key-node value pair
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])
        
        #Capacity and removing
        if len(self.cache) > self.capacity:
            LRU = self.left.next
            #Del LRU from the doubly and the cache
            self.remove(LRU)
            del self.cache[LRU.key]
