class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []  # each item: [height, start_index]
        record = 0

        for i, el in enumerate(heights):
            start = i
            while stack and stack[-1][0] > el:
                h, idx = stack.pop()
                record = max(record, h * (i - idx))
                start = idx  # el is shorter than h, so el can extend left to idx
            stack.append([el, start])

        for h, idx in stack:
            record = max(record, h * (len(heights) - idx))
        return record