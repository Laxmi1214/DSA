class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        s = s.lower()
        word = ""
        for ch in s:
            if ch in "abcdefghijklmnopqrstuvwxyz0123456789":
                word += "".join(ch)
        
        return word == word[::-1]
            

                
