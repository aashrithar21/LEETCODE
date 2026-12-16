class Solution(object):
    def simplifyPath(self, path):
        stack = []
        path = path.split("/")
        for i in path :
            if i == "" or i == ".":
                continue
            if i == "..":
                if stack : stack.pop()
            else :
                stack.append(i)
        return "/" + "/".join(stack)