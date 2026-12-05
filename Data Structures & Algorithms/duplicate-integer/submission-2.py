class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # sorting and checking
        # brute force: checking against every element on every element
        # use a set, use it to compare if its ever in already
        lookup = set()
        for num in nums:
            if num in lookup:
                return True
            else:
                lookup.add(num)
        
        return False
        