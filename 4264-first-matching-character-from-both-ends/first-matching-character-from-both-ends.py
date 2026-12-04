class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        ans=-1
        n=len(s)
        for i in range((n-1)//2+1):
            if s[i]==s[n-i-1]:
                return i
        return ans     