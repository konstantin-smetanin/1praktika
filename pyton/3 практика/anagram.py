def is_anagram(s1, s2):
    if len(s1) != len(s2):
        return False
    c1 = [0] *26
    c2 = [0] *26
    for s in s1:
        ind = d(s) - d("a")
        c1[i]+=1
    for s in s2:
        ind = d(s) - d("a")
        c2[i]+=1
    return c1==c2
print(is_anagram("heart", "earth"))    # True
print(is_anagram("python", "typhon"))  # True
print(is_anagram("hello", "world"))    # False
print(is_anagram("ab", "abc"))         # False
