class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        for num in nums:
            freq[num] += 1
        
        inv_freq = [[] for _ in range(10 ** 4 + 1)]
        for num, count in freq.items():
            inv_freq[count].append(num)

        topk = []
        for candidates in reversed(inv_freq):
            for candidate in candidates:
                topk.append(candidate)

                if len(topk) >= k:
                    return topk
        
        return topk
