class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        A = nums1
        B = nums2
        if len(A) > len(B):
            A,B = B,A
        l = 0 
        r = len(A)-1
        tot = len(A) + len(B)
        half = tot//2
        while True:
            i = (l+r)//2
            j = half-i-2
            Aleft = A[i] if i>=0 else float("-inf")
            Aright = A[i+1] if i+1<len(A) else float("inf")
            Bleft = B[j] if j>=0 else float("-inf")
            Bright = B[j+1] if j+1<len(B) else float("inf")
            if Aleft<= Bright and Bleft<=Aright:
                if tot%2==0:
                    return (max(Aleft, Bleft) + min(Aright, Bright))/2
                else:
                    return min(Aright, Bright)
            elif Aleft >= Bright:
                r=i-1
            else:
                l=i+1
        return 0

        