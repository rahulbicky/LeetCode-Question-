class Solution:
    def reverseWords(self, s: str) -> str:
        stack = []

        for word in s.split():
            stack.append(word)

        result = []

        while stack:
            result.append(stack.pop())

        return " ".join(result)