class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        hashmap = {}
        for word in strs:
            sorted_text = "".join(sorted(word))
            word_list = []
            if sorted_text in hashmap:
                hashmap[sorted_text].append(word)
            else:
                hashmap[sorted_text] = []
                hashmap[sorted_text].append(word)
        
        return list(hashmap.values())


