class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        long_seq = 0
        count = 1

        for n in nums_set:
            if n-1 not in nums_set:
                count = 1

                while n+count in nums_set:
                    count += 1

            long_seq = max(long_seq,count)

        return long_seq