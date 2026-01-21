class Solution:
    def minOperations(self, nums: List[int]) -> int:
        # If all elements are equal, return 0
        if len(set(nums)) == 1:
            return 0
        # Otherwise, one operation on the whole array makes all elements equal to AND of all
        return 1