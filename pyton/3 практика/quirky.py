def quirky_numbers(k: int) -> list[str]:
    result = []
    half_base = 10**k
    max_num = 10 ** (2 * k)
    for s in range(2 * half_base - 1):
        n = s * s
        if n >= max_num:
            break
        left = n // half_base
        right = n % half_base
        if left + right == s:
            result.append(f"{n:0{2 * k}d}")
    return result
print(quirky_numbers(1))
# ['00', '01', '81']

print(quirky_numbers(2))
# ['0000', '0001', '2025', '3025', '9801']
