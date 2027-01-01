class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        unique = set()

        for num in nums:
            unique.add(num)
        
        max_count = 0
        for num in unique:
            if num - 1 not in unique:
                count = 0
                seq = num
                while seq in unique:
                    seq += 1
                    count += 1

                max_count = max(max_count, count)
        
        return max_count
