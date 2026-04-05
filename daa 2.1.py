def longestPalindrome(s: str) -> str:
    def expand(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left+1:right]

    res = ""
    for i in range(len(s)):
        # odd length
        temp1 = expand(i, i)
        # even length
        temp2 = expand(i, i+1)
        
        res = max(res, temp1, temp2, key=len)
    
    return res



print(longestPalindrome("babad")) 