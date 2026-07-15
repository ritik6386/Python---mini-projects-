def binary_search(arr, element):
    start = 0
    end = len(arr) - 1
    steps = 0

    while start <= end:
        print("Steps:", steps, ":", arr[start:end+1])
        steps += 1
        middle = (start + end) // 2
        if arr[middle] == element:
            return middle
        if element < arr[middle]:
            end = middle - 1
        else:
            start = middle + 1
    return -1


my_list = [12, 20, 24, 25, 25, 25, 28, 32]  # a sorted array
target =  25 # We can check the  different outputs of this  program by changing to diffeernt values of target

result = binary_search(my_list, target)

if result != -1:
    print("Element is present at index", result)
else:
    print("Element is not present in the list")