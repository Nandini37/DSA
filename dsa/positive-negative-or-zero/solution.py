class Solution:
    def classify(self, n: int) -> str:
        res = ""
        if n > 0:
            res = "Positive"
        elif n < 0:
            res = "Negative"
        else:
            res = "Zero"
        return res

