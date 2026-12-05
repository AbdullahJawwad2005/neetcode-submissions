class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # dictionary, key -> lookup number, value -> index
        # check if target - current number is in dictionary and if yes then return it
        lookup = {}
        lookup[nums[0]] = 0
        for i in range(1, len(nums)):
            if (target - nums[i]) in lookup:
                return [lookup[target - nums[i]], i]
            else:
                lookup[nums[i]] = i
            
        