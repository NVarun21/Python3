def find_common(l1, l2):
    common = []
    for i in l1:
        if i in l2 and i not in common:
            common.append(i)
    return common

l1 = [1, 2, 3, 4]
l2 = [3, 4, 5, 6]

print(find_common(l1, l2))  
