class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = [ ]
        for i in tokens:
            if i not in "+-*/":
                stack.append(int(i))
            else :
                f = stack.pop()
                s = stack.pop()
            if i == "+" :
                stack.append(s + f)
            elif i == "-" :
                stack.append(s - f)
            elif i =="*" :
                stack.append(s * f)
            elif i =="/" :
                stack.append(int(s / f))
        return stack[-1]