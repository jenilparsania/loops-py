def contains_duplicate(arr):
    return len(arr) != len(set(arr))

arr1 = [1,2,3,1]
arr2 = [1,2,3,4]
print(contains_duplicate(arr1))
print(contains_duplicate(arr2))