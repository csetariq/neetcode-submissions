class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        m, n = len(nums1), len(nums2)

        target = (m + n) // 2

        i, j, k = 0, 0, 0
        prev, curr = 0, 0
        
        while k <= target:
            prev = curr

            if j >= n or i < m and nums1[i] <= nums2[j]:
                curr = nums1[i]
                i += 1
            elif i >= m or j < n and nums2[j] <= nums1[i]:
                curr = nums2[j]
                j += 1
            
            k += 1
        
        if (m + n) % 2 == 0:
            return (prev + curr) / 2.0
        else:
            return float(curr)
