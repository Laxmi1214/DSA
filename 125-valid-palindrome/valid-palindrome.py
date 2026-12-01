class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        s = s.lower()
        word = ""
        for ch in s:
            if ch in "abcdefghijklmnopqrstuvwxyz0123456789":
                word += "".join(ch)
            
        arr = list(word)
        left = 0
        right = len(arr) - 1
        rev = ""
        while(left <= right):
            temp = arr[left]
            arr[left] = arr[right]
            arr[right] = temp
            left += 1
            right -= 1        

        rev = "".join(arr)

        return word == rev



                
