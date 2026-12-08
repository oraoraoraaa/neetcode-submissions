class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_dict, t_dict = {}, {}
        for c_s, c_t in zip(s, t):
            s_dict[c_s] = s_dict.get(c_s, 0) + 1
            t_dict[c_t] = t_dict.get(c_t, 0) + 1
        for k in s_dict:
            if t_dict.get(k) != s_dict.get(k):
                return False
        return True
