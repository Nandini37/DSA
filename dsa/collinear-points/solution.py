class Solution:
    def areCollinear(self, x1: int, y1: int, x2: int, y2: int, x3: int, y3: int) -> bool:
        return (y2 - y1) * (x3 - x1) - (y3 - y1) * (x2 - x1) == 0