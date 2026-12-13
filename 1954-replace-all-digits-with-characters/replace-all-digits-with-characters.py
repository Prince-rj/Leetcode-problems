class Solution:
    def replaceDigits(self, s: str) -> str:
        arr=list(s)
        prev=arr[0]
        for i in range(1,len(s),2):
            ch=ord(prev)+int(arr[i])
            arr[i]=chr(ch)
            if i+1<len(s): prev=arr[i+1]
        return "".join(arr)
        

            