class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        roman = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M':1000
        }
        prev =0
        total = 0
        for c in s:
            curr = roman[c]
            
            if  curr <= prev:
                total += prev
                
            else:
                total -= prev
            prev = curr
        total += prev
            
        return total
                