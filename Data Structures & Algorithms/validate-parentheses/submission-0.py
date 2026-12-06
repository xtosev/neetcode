class Solution:
    def isValid(self, s: str) -> bool:
        stack = [] 
        parovi = {
            ")": "(",
            "]": "[",
            "}": "{"
        }
        for c in s:
            if c in parovi:
                if stack and parovi[c] ==  stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False

    