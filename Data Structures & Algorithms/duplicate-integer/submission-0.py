class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numbers = {}
        for i, x in enumerate(nums):
            numbers[x] = i

        for i, x in enumerate(nums):
            if x in numbers and numbers[x] != i:
                return True

        return False
        
