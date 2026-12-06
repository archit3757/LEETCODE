class Solution(object):
    def letterCasePermutation(self, s):
        """
        :type s: str
        :rtype: List[str]
        """
        
        import sys
        sys.setrecursionlimit(2000000)
        
        ans=[]
        arr=[]
        def f(i):
            if len(arr)==len(s):
                ans.append(''.join(arr))
                return

            if s[i].isalpha():
                arr.append(s[i].upper())
                f(i+1)
                arr.pop()

                arr.append(s[i].lower())
                f(i+1)
                arr.pop()
            else:
                arr.append(s[i])
                f(i+1)
                arr.pop()
        f(0)
        return ans
