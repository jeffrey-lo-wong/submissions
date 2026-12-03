class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # max_heap = [-x for x in nums]
        # heapq.heapify(max_heap)
        # kth_largest = float('-inf')

        # for _ in range(k):
        #     kth_largest = -heapq.heappop(max_heap)
        
        # return kth_largest

        return heapq.nlargest(k, nums)[-1]