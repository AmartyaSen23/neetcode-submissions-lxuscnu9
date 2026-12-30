class Solution:
    def isPalindrome(self, s: str) -> bool:
        s="".join(c.lower() for c in s if c.isalnum())
        S=s[::-1]
        if (s==S):
            print(s)
            print(S)
            return True
        else:
            print(s)
            print(S)
            return False