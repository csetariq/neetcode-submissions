class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        t = len(nums) - k

        def quickSelect(l, r):
            pivot, p = nums[r], l

            for i in range(l, r):
                if nums[i] < pivot:
                    nums[i], nums[p] = nums[p], nums[i]
                    p += 1
            
            nums[p], nums[r] = nums[r], nums[p]

            if p < t:   return quickSelect(p + 1, r)
            elif p > t: return quickSelect(l, p - 1)
            else:       return nums[t]
        
        return quickSelect(0, len(nums) - 1)