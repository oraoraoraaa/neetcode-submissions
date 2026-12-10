class Solution:

    def encode(self, strs: list[str]) -> str:
        encoded_str = ""
        for s in strs:
            encoded_str += str(len(s)) + "#" + s
        return encoded_str

    def decode(self, s: str) -> list[str]:
        decoded_list = []
        idx = 0
        while idx < len(s):
            n_str = ""
            while s[idx] != "#":
                n_str += s[idx]
                idx += 1
            n = int(n_str)
            word = ""
            for _ in range(n):
                idx += 1
                word += s[idx]
            decoded_list.append(word)
            idx += 1
        return decoded_list