def insertion_sort(arr):
    result = arr.copy()
    for i in range(1, len(result)):
        key = result[i]  
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key      
    return result
print(insertion_sort([4, 2, 7, 1, 3, 5]))   # [1, 2, 3, 4, 5, 7]
print(insertion_sort([7, 3, 3, 4, 1]))      # [1, 3, 3, 4, 7]
print(insertion_sort([]))                   # []
