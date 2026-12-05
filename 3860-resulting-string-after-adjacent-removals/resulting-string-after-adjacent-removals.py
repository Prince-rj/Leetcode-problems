class Solution:
    def resultingString(self, s: str) -> str:
        st=deque()
        for i in s:
            if len(st)!=0 and abs(ord(st[-1])-ord(i))==1:
                st.pop()
            elif len(st)!=0 and ((ord(st[-1])-ord('a')==0 and ord(i)-ord('a')==25) or (ord(st[-1])-ord('a')==25 and ord(i)-ord('a')==0)):
                st.pop()
            else: st.append(i)
        if len(st)==0: return ""
        ans=""
        for i in st:
            ans+=i
        return ans

