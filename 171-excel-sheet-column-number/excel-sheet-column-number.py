class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        result = 0
        for ch in columnTitle:
            result = result * 26 + (ord(ch) - ord('A') + 1)

        return result


#approach = A = 1, B = 2, ...... y = 25, z = 26, AA = 1*26^1 + 1*26^0 = 27
#AAA = 1*26^2 + 1*26^1 + 1*26^0 = 703
