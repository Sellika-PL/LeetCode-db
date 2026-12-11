class Solution:
    def firstUniqChar(self, s: str) -> int:
        for i in range(len(s)):
            l=s[:i] + s[i + 1:]
            
            if s[i] not in l:
                return i
        return -1
        