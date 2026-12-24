# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        fast,slow = head, head # Start at the same pointer

        while fast and fast.next: # Check whether fast reaches Null, as fast.next.next will crash the program
            slow = slow.next # Floyd's Tortoise and Hare
            fast = fast.next.next
            if fast == slow:
                return True
        return False
