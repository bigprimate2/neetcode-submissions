class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures) # account future 0's
        stack = []
        for i, el in enumerate(temperatures):
            while stack and el > stack[-1][0]:
                Temp, Ind = stack.pop()
                result[Ind] = i - Ind
            stack.append([el, i])
        return result
