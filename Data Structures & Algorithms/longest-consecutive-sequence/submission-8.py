class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num = list(set(nums))
        count = 0
        for i in range(len(num) -1):
            if num[i] == num[i+1]:
                continue
            if (num[i+1] - num[i]) == 1:
                count +=1
            if count == 1:
                count += 1
        print(num)
        if nums is None:
            return 0
        if len(nums) == 1:
            return 1
        
        
        return count


