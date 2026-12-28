class MedianFinder:

    def __init__(self):
        # okay so need a max and min heap
        # max for lower half so it sits on top and min for upper half
        # and middle depends on number in both and mean 
        self.min_vals = []
        heapq.heapify_max(self.min_vals)
        self.max_vals = []
        heapq.heapify(self.max_vals)



        

    def addNum(self, num: int) -> None:
        # add a number and balance out the two heaps
        
        # cases? if [2, 1, 0] and [4, 5] and the number is 3 add to the second. why? because size is less. so basically if after adding the size difference is 2 or more we adjust until equal. and if empty then add to min. just add first
        if not self.min_vals or num <= self.min_vals[0]:
            heapq.heappush_max(self.min_vals, num)
        else:
            heapq.heappush(self.max_vals, num)

        if len(self.min_vals) - len(self.max_vals) > 1:
            val = heapq.heappop_max(self.min_vals)
            heapq.heappush(self.max_vals, val)
        
        if len(self.max_vals) - len(self.min_vals) > 1:
            val = heapq.heappop(self.max_vals)
            heapq.heappush_max(self.min_vals, val)

        
        

    def findMedian(self) -> float:

        if len(self.max_vals) > len(self.min_vals):
            return self.max_vals[0]
        elif len(self.max_vals) < len(self.min_vals):
            return self.min_vals[0]
        else:
            return (self.min_vals[0] + self.max_vals[0])/2
        
        