class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        left_len = [1] * n
        left_diff: list[int | None] = [None] * n
        ans = 1
        for i in range(1, n):
            d = nums[i] - nums[i - 1]
            if left_diff[i - 1] == d:
                left_len[i] = left_len[i - 1] + 1
            else:
                left_len[i] = 2
            left_diff[i] = d
            ans = max(ans, left_len[i])
        if ans == n:
            return n
        right_len = [1] * n
        right_diff: list[int | None] = [None] * n
        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]
            if right_diff[i + 1] == d:
                right_len[i] = right_len[i + 1] + 1
            else:
                right_len[i] = 2
            right_diff[i] = d
        for i in range(n):
            if i > 0:
                ans = max(ans, left_len[i - 1] + 1)
            if i + 1 < n:
                ans = max(ans, right_len[i + 1] + 1)
            if 0 < i < n - 1:
                gap = nums[i + 1] - nums[i - 1]
                if gap % 2 == 0:
                    diff = gap // 2
                    l_part = left_len[i - 1] if left_diff[i - 1] == diff else 1
                    r_part = right_len[i + 1] if right_diff[i + 1] == diff else 1
                    ans = max(ans, l_part + r_part + 1)
        return min(ans, n)