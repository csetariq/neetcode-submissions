class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        f = list(nums)
        for i in range(1, len(nums)):
            f[i] *= f[i - 1]

        r = list(nums)
        for i in range(len(nums) - 2, -1, -1):
            r[i] *= r[i + 1]

        ans = [0] * len(nums)
        for i in range(len(nums)):
            ans[i] = (f[i - 1] if i > 0 else 1) * (r[i + 1] if i < len(nums) - 1 else 1)

        return ans
