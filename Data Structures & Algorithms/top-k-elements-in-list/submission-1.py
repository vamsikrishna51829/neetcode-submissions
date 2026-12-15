class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequent = {}

        output = []

        for i in nums:
            if i in frequent.keys():
                frequent[i] += 1

            else:
                frequent[i] = 1

        sorted_freq = sorted(frequent.items(),key=lambda x:x[1],reverse=True)

        for i in range(k):
            output.append(sorted_freq[i][0])

        return output