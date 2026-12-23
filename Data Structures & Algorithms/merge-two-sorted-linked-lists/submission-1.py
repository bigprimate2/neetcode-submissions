# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        curr1 = list1 #Track such that you do not lose the original LL's
        curr2 = list2
        newList = ListNode() # Create the dummy node to append the elements
        head = newList # To keep track the head (First element of the LL) -> which is 0 since the def is val=0^^^
            
        while curr1 and curr2: #Ensure that both curr1 and curr2 is not None (Empty nodes cannot compare)
            if curr1.val < curr2.val:
                newList.next = curr1 
                curr1 = curr1.next # Move pointer
            else:
                newList.next = curr2
                curr2 = curr2.next
            newList = newList.next # Move pointer of the list, if not you just keep changing the first element
        newList.next = curr1 or curr2 # Attach the rest of the other LL to newList
        return head.next # Return next because initial value is 0 ^^^