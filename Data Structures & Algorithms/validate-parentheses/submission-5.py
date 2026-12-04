class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1:
            return False

        pairs = {
            "[" : "]",
            "{" : "}",
            "(" : ")"
        }

        stack = []

        for c in s:
            if c in pairs:
                stack.append(c)
            else:
                if len(stack) and stack[len(stack) - 1] in pairs and pairs[stack[len(stack) - 1]] == c:
                    stack.pop()
                else:
                    stack.append(c)

        return len(stack) == 0
