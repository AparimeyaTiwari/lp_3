'''
def knap_dp(weight,value,capacity):
    n = len(weight)
    table = [[0]*(capacity+1) for y in range(n+1)]
    
    for i in range(1,n+1):
        for w in range(1,capacity+1):
            if(weight[i-1]>w):
                table[i][w] = table[i-1][w]
            else:
                table[i][w] = max(table[i-1][w],value[i-1]+table[i-1][w-weight[i-1]])

    w = capacity
    selected = []
    for i in range(n,0,-1):
        if(table[i][w] != table[i-1][w]):
            selected.append(i-1)
            w -= weight[i-1]

    selected.reverse()
    return table[n][capacity-1],selected

weights = [3, 2, 4, 5, 1]
profits = [50, 40, 70, 80, 10]  
capacity = 7

max_profit, items = knap_dp(weights, profits, capacity)
print("Maximum Profit:", max_profit)
print("Items in Knapsack:", items)  
'''

class Solve:

    def knap_sack(self,capacity:int,weight:list,values:list):
        n = len(weight)
        dp = [[0]*(capacity+1) for _ in range(n+1)]

        for i in range(1,n+1):
            for w in range(1,capacity+1):
                if(weight[i-1]>w):
                    dp[i][w] = dp[i-1][w]
                else:
                    dp[i][w] = max(dp[i-1][w],values[i-1]+dp[w-weight[i-1]])
        
        w = capacity
        selected = []
        for i in range(n,0,-1):
            if(dp[i][w] != dp[i-1][w]):
                selected.append(i-1)
                w -= weight[i-1]
        selected.reverse()
        return dp[n][capacity-1],selected

weights = [3, 2, 4, 5, 1]
profits = [50, 40, 70, 80, 10]  
capacity = 7
obj = Solve()

max_profit, items = obj.knap_sack(weights, profits, capacity)
print("Maximum Profit:", max_profit)
print("Items in Knapsack:", items)  