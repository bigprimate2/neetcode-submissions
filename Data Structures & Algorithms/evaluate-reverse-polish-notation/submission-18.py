class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        a = 0
        b = 0 
        for i in range(len(tokens)):
            if tokens[i] not in '+-*/':
                stack.append(int(tokens[i]))
            else:
                a = int(stack.pop())
                b = int(stack.pop())
            if tokens[i] == "+":
                stack.append(b + a)
            if tokens[i] == '-':
                stack.append(b - a)
            if tokens[i] == '*':
                stack.append(b * a)
            if tokens[i] == '/':
                stack.append(int(b / a))
        return stack[0]
                