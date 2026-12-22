class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for ch in s:
            if ch in {"(", "[", "{"}:
                stack.append(ch)
            if ch in {")", "]", "}"}:
                match ch:
                    case ")":
                        expected = "("
                    case "]":
                        expected = "["
                    case "}":
                        expected = "{"
                    case _:
                        raise ValueError("unexpected")
                if not stack or stack[-1] != expected:
                    return False
                stack.pop()
        return True if not stack else False
