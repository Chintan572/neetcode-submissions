class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        arr = set()

        for i in range(len(nums)):
            dig = nums[i-1]
            if dig in arr:
                return True
            else:
                arr.add(dig)
        
        return False