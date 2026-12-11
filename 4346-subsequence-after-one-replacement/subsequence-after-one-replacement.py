class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        # l=0
        # i=0
        # while i<len(t) and l<len(s):
        #     if s[l]==t[i]:
        #         l+=1
        #     i+=1
        # if l==len(s): return True

        # r=0
        # i=len(t)-1
        # while i>=0 and r<len(s):
        #     if s[len(s)-1-r]==t[i]:
        #         r+=1
        #     i-=1
        # return (l+r>=(len(s)-1))
        match_0 = 0  # Max characters matched with 0 replacements
        match_1 = 0  # Max characters matched with 1 replacement
        
        for char_t in t:
            # Next potential match_1 is achieved by using a replacement 
            # on the next character of s after match_0
            next_match_1 = match_1
            if match_0 < len(s):
                next_match_1 = max(next_match_1, match_0 + 1)
            
            # Standard natural matching
            if match_0 < len(s) and char_t == s[match_0]:
                match_0 += 1
            if match_1 < len(s) and char_t == s[match_1]:
                next_match_1 = max(next_match_1, match_1 + 1)
                
            match_1 = next_match_1
            
        return match_1 >= len(s)