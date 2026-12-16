class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        OtC = {')':'(', ']':'[', '}': '{'}

        for i in s:
            if i in OtC:
                if stack and stack[-1] == OtC[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        return True if not stack else False