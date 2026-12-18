class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]
        suffix = [1]
        output = []
        i, j = 0, len(nums)-1

        for i in range(len(nums)-1):
            prefix.append(prefix[i]*nums[i])

            suffix.append(nums[len(nums)-1-i]*suffix[i])

        suffix = suffix[::-1]

        for i in range(len(nums)):
            output.append(prefix[i]*suffix[i])

        return output