def greedy_knapsack(items, capacity):
    total_value=0
    for value, weight in sorted([(v,w)for w,v in items],reverse=True):
        if weight <= capacity:
            capacity -= weight
            total_value += value
        return total_value
print(greedy_knapsack([(2, 10), (3, 15), (5, 30)], 5))   # 30
print(greedy_knapsack([(6, 10), (5, 9), (5, 8)], 10))    # 10 --- не оптимально!
    
