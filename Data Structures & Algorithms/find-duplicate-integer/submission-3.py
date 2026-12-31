class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        
        #Also can use FLoyd's Hare and tortoise! For O(1) Space
        '''
        Since there is always a loop, there would be a linked list cycle in the array.
        [1, 3, 2, 2]
        1 -> 3 -> 2 -> 2-> 2 -> 2, assuming that that the the number is pointing to the index (Qn states [1,n])      
        '''
        
        fast, slow = 0, 0 
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break
        
        # We can do this because the distance between the start and the intersection and the intersection 
        # between the repeated number is the same

        '''
        [1, 3 , 2, 2] 
        Index 0 - 4

        0 -> 1 -> 4 -> 1 -> 4 -> 1 -> 4

        The distance between first index and intersection (2) is 2
        The distance between intersection and slow pointer is 2

        '''
        slow2 = 0
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow
