import heapq
class MedianFinder:

    def __init__(self):
        self.max_heap = []
        self.min_heap = []

    def addNum(self, num: int) -> None:
        heapq.heappush_max(self.max_heap, num)
        max_element = heapq.heappop_max(self.max_heap)
        heapq.heappush(self.min_heap, max_element)

        if len(self.max_heap) != len(self.min_heap):
            min_element = heapq.heappop(self.min_heap)
            heapq.heappush_max(self.max_heap, min_element)

    def findMedian(self) -> float:
        if len(self.max_heap) == len(self.min_heap):
            return (self.max_heap[0] + self.min_heap[0]) / 2
        
        return self.max_heap[0]


# h1 [1]
# h2 [2]

        
# h1 [1,2]
# h2 [3]

# to add a new number:
# [1]
# [2,3] push the new element

# [1]
# [3] 2

# [1,2,3,4] 10
# [6,7,8,9]
#################
# []
# []

# []
# [1]

# []
# [] 1

# [1] 2
# []
# push in the min heap
# pop from the min heap -> this is always the min element in the min heap
# push in the max heap -> I am gonna put it in the correct prdered positon