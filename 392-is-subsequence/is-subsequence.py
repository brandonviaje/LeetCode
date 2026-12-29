class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        """
        determine if s is a subsequence of t

        if len(t) < len(s), s cannot be a subsequence

        have a ptr for s, iterate through t. if the curr idx of s[i] matches wit t[i], then increment idx of s
        if our idx ptr ever == len(s), we were able to reach the end of s -> able to find a subsequence from t
        """

        if s == "":
            return True

        if len(t) < len(s):
            return False

        idx = 0

        for i in range(len(t)):

            if idx >= len(s):
                return True

            if t[i] == s[idx]:
                idx += 1

        return idx >= len(s)