def longest_increasing_subsequence(nums):
    if not nums:
        return 0
    
    n = len(nums)
    dp = [1] * n  # dp[i] — длина LIS, заканчивающейся в индексе i
    
    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i]:  # строго меньше — важно для «строго возрастающей»
                if dp[j] + 1 > dp[i]:
                    dp[i] = dp[j] + 1
    
    return max(dp)


if __name__ == "__main__":
    print(longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]))  # 4
    print(longest_increasing_subsequence([0, 1, 0, 3, 2, 3]))            # 4
    print(longest_increasing_subsequence([7, 7, 7, 7]))                  # 1
    print(longest_increasing_subsequence([]))                            # 0
