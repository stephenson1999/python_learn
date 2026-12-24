codes = []
for i in range(8):
    n = bin(i)
    v = n[2:]
    v = v.zfill(3)
    codes.append(v)

profit = [10,20,5]

weight = [5,8,2]

total_profits = []

total_weights = []

for i in range(8):  
    profits = []
    weights = []
    for n in range(3):
        if int(codes[i][n]) == 1:
            profits.append(profit[n])
            weights.append(weight[n])
    total_profits.append(sum(profits))
    total_weights.append(sum(weights))

correct_weights = []
correct_profits = []
for i in range(8):
    if total_weights[i] <= 8:
        correct_weights.append(total_weights[i])
        correct_profits.append(total_profits[i])

most_profit = max(correct_profits)
print("The most money you can get is: ",most_profit)






    
        
        
