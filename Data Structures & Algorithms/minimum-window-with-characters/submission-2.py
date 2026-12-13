class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        target = {}
        for ch in t:
            target[ch] = target.get(ch, 0) + 1
        need = len(target)

        freq = {}
        have = 0
        left = 0
        best_start, best_len = 0, len(s) + 1
        for right, ch in enumerate(s):
            freq[ch] = freq.get(ch, 0) + 1
            if ch in target and freq[ch] == target[ch]:
                have += 1

            while have == need:
                window_len = right - left + 1
                if window_len < best_len:
                    best_start, best_len = left, window_len
                if s[left] in target and freq[s[left]] == target[s[left]]:
                    have -= 1
                freq[s[left]] -= 1
                left += 1

        return "" if best_len > len(s) else s[best_start : best_start + best_len]
