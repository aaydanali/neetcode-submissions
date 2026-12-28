class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [1] * len(nums)
        right = [1] * len(nums)
        
        product = 1
        for i in range(len(nums)):
            left[i] = product
            product *= nums[i]
        
        product = 1
        for i in range(len(nums) - 1, -1, -1):
            right[i] = product
            product *= nums[i]

        output = []
        for i in range(len(nums)):
            output.append(left[i] * right[i])
        return output
