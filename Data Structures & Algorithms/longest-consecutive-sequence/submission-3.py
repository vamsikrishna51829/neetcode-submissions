class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(list(set(nums)))
        long_seq = 1
        count = 1

        if not nums:
            return 0

        for i in range(1,len(nums)):
            if nums[i-1] != nums[i]-1:
                count = 1

            else:
                count += 1

            long_seq = max(long_seq,count)

        return long_seq