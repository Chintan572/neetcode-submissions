class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        arr = set(nums)
        res = len(nums)

        if res == len(arr):
            return False
        else:
            return True