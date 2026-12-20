class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        #(target - position) / speed <= current comparisons, become one fleet and pop
        stack = []
        together = dict(zip(position, speed))
        together = dict(sorted(together.items())) #Sort in order to 

        for pos, fast in together.items():
            current = (target - pos) / fast
            while stack and stack[-1] <= current:
                stack.pop()
            else:
                stack.append(current)
        return len(stack)