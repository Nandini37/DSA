class Solution:
    def interest(self, principal: float, rate: float, time: float) -> list[float]:
        simpleInterest = principal * rate * time / 100
        compoundInterest = principal * (1 + rate/100)**time - principal
        
        return [round(simpleInterest,2),round(compoundInterest,2)]