class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        currentSum = 0
        maxSum = nums[0]
        for num in nums:
            currentSum = max(currentSum, 0) + num
            maxSum = max(currentSum, maxSum)

        return maxSum
        