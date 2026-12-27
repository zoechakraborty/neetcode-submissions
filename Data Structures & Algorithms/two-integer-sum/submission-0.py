class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict1 = {}

        for i, x in enumerate(nums):
            c = target - x
            if c in dict1:
                return [dict1[c], i]
            dict1[x] = i