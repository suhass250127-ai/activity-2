from collections import Counter

def minWindow(s: str, t: str) -> str:
    if not t or not s:
        return ""

    countT = Counter(t)
    window = {}
    have, need = 0, len(countT)

    res = [-1, -1]
    res_len = float("inf")
    left = 0

    for right in range(len(s)):
        char = s[right]
        window[char] = window.get(char, 0) + 1

        if char in countT and window[char] == countT[char]:
            have += 1

        while have == need:
            if (right - left + 1) < res_len:
                res = [left, right]
                res_len = right - left + 1

            window[s[left]] -= 1
            if s[left] in countT and window[s[left]] < countT[s[left]]:
                have -= 1

            left += 1

    left, right = res
    return s[left:right+1] if res_len != float("inf") else ""



print(minWindow("ADOBECODEBANC", "ABC"))  