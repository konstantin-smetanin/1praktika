def knapsack_bruteforce(items, capacity):
    def best(index, remaining):
        if index == len(items):
            return 0
        without_item = best(index + 1, remaining)
        weight, value = items[index]
        with_item = 0
        if weight <= remaining:
            with_item = value + best(index + 1, remaining - weight)
        return max(with_item, without_item)
    return best(0, capacity)
if __name__ == "__main__":
    items = [(2, 10), (3, 15), (5, 30)]
    result = knapsack_bruteforce(items, 5)
    print(result)   # 30 — берём предмет весом 5
    items = [(2, 20), (3, 15), (5, 30), (1, 25), (4, 10)]
    result = knapsack_bruteforce(items, 7)
    print(result)   # 60
