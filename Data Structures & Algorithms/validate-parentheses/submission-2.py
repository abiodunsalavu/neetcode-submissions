class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs  ={
            ")" : "(",
            "]" : "[",
            "}" : "{"
        }
        for bracket in s:
            if bracket in pairs:
                if not stack:
                    return False
                comparison = stack.pop()
                if comparison != pairs[bracket]:
                    return False
            else:
                stack.append(bracket)
        return not stack 
