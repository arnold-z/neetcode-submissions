class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        if len(s) < 2:
            return False

        for i in range(len(s)):
            if s[i] != '}' and s[i] != ']' and s[i] != ')':
                stack.append(s[i])
            else:
                if len(stack) == 0:
                    return False
                popped_element = stack.pop()
                if (s[i] == '}' and popped_element != '{'):
                    return False
                if (s[i] == ']' and popped_element != '['):
                    return False
                if (s[i] == ')' and popped_element != '('):
                    return False
        return len(stack) == 0
                