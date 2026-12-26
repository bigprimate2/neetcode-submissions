# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #Find the middle of the LL
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        #Reverse the second half of the LL
        second = slow.next
        prev = slow.next = None
        while second:
            tmp = second.next
            second.next = prev
            prev = second
            second = tmp
        
        #Merge both lists
        first, second = head, prev #First half, plus reversed second half
        while second:
            tmp1, tmp2 = first.next, second.next #Store the pointer links so that you won't lose the original pointers
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2

        #Drawing Explanation
        """
        2, 4, 6, 8
        Goal = [2, 8, 4, 6]

        Find Middle using F&S
        slow pointer = 4
        fast pointer = 8

        Reverse Second half of LL (Starts from slow)
        Store fut
        4 -> None
        prev = curr
        curr = fut

        [8, 6] # Second half! 

        Merge Both lists
        Two pointers will be start of respective lists,
        First = [2, 4], second = [8, 6]

        Need to change pointers of both LL, while storing the next pointers in order to not lose the lists
        tmp1, tmp2 = [4] (First.next) , [6] (Second.next)
        Change the pointers
        [2 -> 8], [8 -> 4]
        Shift the current pointers, until the last pointer reaches None

        Lowkey why LL so hard :(
        
        """
