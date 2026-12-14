class Solution:
    def isValid(self, s: str) -> bool:
        hmap = {
            ']':'[',
            ')':'(',
            '}':'{'
        }
        stack = []

        for char in s:
            if char in hmap.values():
                stack.append(char)
            else:
                if not stack:
                    return False
                if stack[-1] == hmap[char]:
                    stack.pop()
                else:
                    return False
        
        if not stack:
            return True
        return False