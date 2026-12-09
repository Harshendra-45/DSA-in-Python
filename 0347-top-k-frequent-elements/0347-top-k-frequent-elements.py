class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        group = {}
        for i in nums:
            group[i] = group.get(i, 0) + 1
        result = sorted(
        group.items(),
        key=lambda x: x[1],
        reverse=True)
        ans = []
        for i in range(k):
            ans.append(result[i][0])

        return ans
