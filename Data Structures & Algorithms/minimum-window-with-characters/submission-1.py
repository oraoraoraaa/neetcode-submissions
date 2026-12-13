class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        target = {}
        for ch in t:
            target[ch] = target.get(ch, 0) + 1
        need = len(target)

        freq = {}
        left = 0
        have = 0
        shortest = len(s) + 1
        best_start = -1
        for right, ch in enumerate(s):
            freq[ch] = freq.get(ch, 0) + 1
            if ch in target and freq[ch] == target[ch]:
                have += 1
            while have == need:
                if right - left + 1 < shortest:
                    shortest = right - left + 1
                    best_start = left
                if s[left] in target and freq[s[left]] == target[s[left]]:
                    have -= 1
                freq[s[left]] -= 1
                left += 1
        if best_start == -1:
            return ""
        return s[best_start : best_start + shortest]
