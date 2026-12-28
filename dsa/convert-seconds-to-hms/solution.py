class Solution:
    def seconds_to_hms(self, totalSeconds: int) -> list[int]:
        hours = totalSeconds // 3600
        minutes = (totalSeconds % 3600) // 60
        seconds = totalSeconds % 60
        return [hours, minutes, seconds]
        
        return