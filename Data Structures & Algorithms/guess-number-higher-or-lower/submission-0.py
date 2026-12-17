# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        m1, m2 = 1, n
        while True:
            if guess(m1) == 0:
                return m1
            if guess(m2) == 0:
                return m2
            r = (m1+m2)//2
            result = guess(r)
            if result == 0:
                return r
            elif result == 1:
                m1 = r + 1
            else:
                m2 = r - 1
            

        
        