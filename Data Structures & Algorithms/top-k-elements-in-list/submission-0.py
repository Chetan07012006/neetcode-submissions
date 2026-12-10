class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if k == len(nums):
            return nums
        # map_count = {}
        # for n in nums:
        #    count[ord(n) - ord()]
        count = Counter(nums)
        heap: list[tuple[int, int]] = []
        for num, freq in count.items():
            heapq.heappush(heap, (freq, num))
            if len(heap) > k:
                heapq.heappop(heap)
        return [num for _, num in heap]
