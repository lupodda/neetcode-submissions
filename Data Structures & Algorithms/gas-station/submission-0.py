class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # if this is valid I can increment i -> gas[i] + tank - cost[i] >= 0
        # start is my starting point but also my goal 
        # if the previous condition is not satisifyed I start from that gas station

        if sum(gas) < sum(cost):
            return -1
        
        tank = 0
        start = 0
        l = len(gas)

        for i in range(l):
            tank = gas[i]+tank-cost[i]
            if tank < 0:
                tank = 0
                start = i+1
                
        return start
            



