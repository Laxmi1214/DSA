class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        hashmap = {}

        for num in nums:
            if num in hashmap:
                hashmap[num] += 1
            else:
                hashmap[num] = 1

        sorted_dict = dict(sorted(hashmap.items(), key = lambda item : item[1]))

        most_frequent = dict(list(sorted_dict.items())[-k:])

        return list(most_frequent.keys())