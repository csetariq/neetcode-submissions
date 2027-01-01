from bisect import bisect_left

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)):
            complement = target - numbers[i]

            potential_j = bisect_left(numbers, complement, lo=i + 1)

            if potential_j < len(numbers) and numbers[potential_j] == complement:
                return [i + 1, potential_j + 1]
        
        return [-1, -1]
