class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        pref = [-1] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            pref[i] = j
            j += 1
        if pref[-1] != -1:
            return True
        suff = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1
        if n == 1:
            return True
        if suff[1] > 0:
            return True
        if pref[n - 2] != -1 and pref[n - 2] < m - 1:
            return True
        for i in range(1, n - 1):
            left = pref[i - 1]
            right = suff[i + 1]
            if left != -1 and right != -1 and left + 1 < right:
                return True
        return False
