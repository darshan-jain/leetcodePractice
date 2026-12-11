class Solution(object):
    def isValid(self, stt):
        """
        :type s: str
        :rtype: bool
        """
        s = []
        for c in stt:
            if c=='(':
                s.append(')')
            elif c =='{':
                s.append('}')
            elif c == '[':
                s.append(']')
            else:
                if s and s[-1]==c:
                    s.pop()
                else:
                    return False
        return True if len(s)==0 else False
        