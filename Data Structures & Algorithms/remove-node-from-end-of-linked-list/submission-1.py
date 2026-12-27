# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        length = 0
        #Length of the List
        while curr:
            length += 1
            curr = curr.next
        
        #Edge cases to remove the head of the list in the case n == length of LL
        if length == n:
            return head.next
        
        curr = head
        count = 1

        #Pass through again, removing the nth node from the end and returning the original LL
        while curr and curr.next:
            if count == length - n:
                curr.next = curr.next.next
                curr = curr.next
                break
            else:
                curr = curr.next 
                count += 1
        return head