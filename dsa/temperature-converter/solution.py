class Solution:
    def convert(self, temp: float, scale: str) -> float:
        if scale == "C":
            res = temp * 9 / 5 + 32
        else:
            res = (temp - 32) * 5 / 9
        
        return round(res,2)

        