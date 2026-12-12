class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = second = 0
        for x in nums:
            val = abs(x)
            if val > first:
                second = first
                first = val
            elif val > second:
                second = val
        return first * second * 10**5