class Solution:
    def frequencySort(self, s: str) -> str:
        hashmap = {}

        for ch in s:
            if ch in hashmap:
                hashmap[ch] += 1
            else:
                hashmap[ch] = 1

        sorted_hashmap = dict(sorted(hashmap.items(), key = lambda item : -item[1]))

        result = "".join(ch * freq for ch, freq in sorted_hashmap.items())

        return result