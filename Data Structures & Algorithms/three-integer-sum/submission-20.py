class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #two pointers work best with sorted nums
        sortedNums = sorted(nums)
        res = []
        # iterate through the sorted loop
        for i in range(len(sortedNums)):
            left, right = i+ 1, len(nums) -1
            
            #i > 0 for wraparound and check whether the elements are not duplicates
            if i > 0 and sortedNums[i] == sortedNums[i - 1]:
                continue 

            target = -sortedNums[i] #target is something 2 pointers always find

            while left < right:
                pointerSum = sortedNums[left] + sortedNums[right]

                if pointerSum == target:
                    res.append([sortedNums[left], sortedNums[right], sortedNums[i]])
                    left += 1
                    right -= 1
                    while left < right and sortedNums[left] == sortedNums[left - 1]:
                        left += 1
                    while left < right and sortedNums[right] == sortedNums[right + 1]:
                        right -= 1
               
                elif pointerSum < target:
                    left += 1
                
                elif pointerSum > target:
                    right -= 1
        return res