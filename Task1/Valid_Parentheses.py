class Solution:
    def isValid(self, s: str) -> bool:
        dictionary = {")": "(", "}": "{", "]": "["}
        stack = []
        for char in s:
            if char in dictionary:
                if stack:
                    top_element = stack.pop()
                else:
                    top_element = ''
                if dictionary[char] != top_element:
                    return False
            else:
                stack.append(char)
        if not stack:
            return True
        else:
            return False
