# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #Dummy node to mark beginning
        tmp = ListNode(0, head)
        left = tmp
        right = head

        #Shift right pointer by n, as left pointer will end up at the node where you want to skip
        while n > 0 and right:
            right = right.next 
            n -= 1
        
        #Shift both to the end, make sure left is at the node
        while right: 
            left = left.next
            right = right.next

        #Skip the Nth node from the back
        left.next = left.next.next

        #Return the head of the dummy node
        return tmp.next