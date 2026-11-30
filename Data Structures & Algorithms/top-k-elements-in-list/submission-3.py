class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        ls = []
        for i in nums:
            seen[i] = seen.get(i, 0) + 1 
        
        for i in range(k):
            ls.append(max(seen, key=seen.get))
            seen.pop(max(seen, key=seen.get))

        return ls

