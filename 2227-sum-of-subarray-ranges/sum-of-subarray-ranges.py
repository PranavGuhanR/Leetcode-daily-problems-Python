class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        def maxima(nums):  
            total, stack = 0, [-1]  
            for r, x in enumerate([*nums, inf]):
                while len(stack) > 1 and nums[stack[-1]] <= x:
                    i = stack.pop()
                    l = stack[-1]
                    total += nums[i] * (i - l) * (r - i) 
                stack.append(r)
            return total

        return maxima(nums) + maxima([-x for x in nums])