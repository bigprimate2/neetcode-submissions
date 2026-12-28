"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        hm = {None : None}              # Initialize hm to check edge cases of random = Null, 
                                        #so that it won't point to index -1

        curr = head
        new_head = None

        #Create nodes without linking them
        while curr:
            copy = Node(curr.val)
            if new_head is None:        #Track the head of the new list
                new_head = copy
            hm[curr] = copy             #Hashmap is to create references of where the pointers should go
                                        #For example #100 (Old List) -> #201 (New List)
                                        #Basically stores the connections because curr has a random and a next 
            curr = curr.next
        
        #Link them!
        curr = head 
        while curr:                     
            copy = hm[curr]             #Copy the node instead, and assign the next and randoms
            copy.next = hm[curr.next]
            copy.random = hm[curr.random]
            curr = curr.next
        return new_head

