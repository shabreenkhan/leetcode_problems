class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0 
        mn = float('inf')
        sum_ = 0
        for right in range(len(nums)):
            sum_ = sum_ + nums[right]
            while sum_ >= target:
                length = right - left + 1
                mn = min(mn,length)
                sum_ = sum_ - nums[left]
                left += 1
        if mn == float('inf'):
            return 0
        else:
            return mn