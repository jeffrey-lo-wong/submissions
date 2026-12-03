class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # freq = {}
        # for c in tasks:
        #     freq[c] = freq.get(c, 0) + 1

        freq = Counter(tasks)
        max_heap = [-c for c in freq.values()]
        heapq.heapify(max_heap)

        time = 0
        cooldown = deque() 

        while max_heap or cooldown:
            time += 1
            if max_heap:
                cnt = heapq.heappop(max_heap) + 1  
                if cnt != 0:
                    cooldown.append((cnt, time + n))
            if cooldown and cooldown[0][1] <= time:
                heapq.heappush(max_heap, cooldown.popleft()[0])

        return time
        
        # max_heap = []
        # heapq.heapify(max_heap)