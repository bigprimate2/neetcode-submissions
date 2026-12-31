class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        record = {}
        for i, el in enumerate(nums):
            if el in record:
                return el
            else:
                record[el] = i
        return el