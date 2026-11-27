class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_text="".join(ch.lower() for ch in s if ch.isalnum())
        p=0
        q=len(clean_text)-1

        while(p<=q):
            if clean_text[p]!=clean_text[q]:
                return False
            p+=1
            q-=1
        return True  
        