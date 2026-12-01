arr = [6, 5, 4, 3, 2, 1]
arr_size = len(arr)
print("Original array:", arr)

def reverseArray(arr, arr_size):
    for i in range(arr_size // 2):
        j = arr_size - 1 - i
        temp = arr[i]
        arr[i] = arr[j]
        arr[j] = temp

reverseArray(arr, arr_size)
print("Reversed array:", arr)
