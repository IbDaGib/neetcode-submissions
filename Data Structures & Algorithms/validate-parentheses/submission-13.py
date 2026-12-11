class Solution:
    def isValid(self, s: str) -> bool:
        dict = {')':'(', '}': '{', ']': '['}
        stack = []
        for i in s:
            if i not in dict:
                stack.append(i)
            else:
                if not stack:
                    return False
                if stack.pop() != dict[i]:
                    return False
        return len(stack) == 0