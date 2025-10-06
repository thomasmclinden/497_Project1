import os
from datetime import datetime
from heapq import heapify, heappop

# QuickSort
def quicksort(arr, key=lambda x: x):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if key(x) < key(pivot)]
    middle = [x for x in arr if key(x) == key(pivot)]
    right = [x for x in arr if key(x) > key(pivot)]
    return quicksort(left, key) + middle + quicksort(right, key)

# MergeSort
def mergesort(arr, key=lambda x: x):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = mergesort(arr[:mid], key)
    right = mergesort(arr[mid:], key)
    return merge(left, right, key)

def merge(left, right, key):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# HeapSort
def heapsort(arr, key=lambda x: x):
    heap = [(key(item), item) for item in arr]
    heapify(heap)
    sorted_arr = [heappop(heap)[1] for _ in range(len(heap))]
    return sorted_arr

# Binary Search
def binary_search(arr, target, key=lambda x: x):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        mid_val = key(arr[mid])
        if mid_val == target:
            return arr[mid]
        elif mid_val < target:
            low = mid + 1
        else:
            high = mid - 1
    return None

# File Organizer
def get_files(directory):
    files = []
    for entry in os.scandir(directory):
        if entry.is_file():
            info = entry.stat()
            files.append({
                'name': entry.name,
                'size': info.st_size,
                'type': os.path.splitext(entry.name)[1],
                'date': datetime.fromtimestamp(info.st_mtime)
            })
    return files

def sort_files(files, method='quicksort', by='name'):
    key_map = {
        'name': lambda x: x['name'].lower(),
        'size': lambda x: x['size'],
        'type': lambda x: x['type'].lower(),
        'date': lambda x: x['date']
    }
    key_func = key_map.get(by, key_map['name'])
    if method == 'quicksort':
        return quicksort(files, key=key_func)
    elif method == 'mergesort':
        return mergesort(files, key=key_func)
    elif method == 'heapsort':
        return heapsort(files, key=key_func)
    else:
        raise ValueError("Unknown sorting method")

# Example Usage
if __name__ == "__main__":
    directory = input("Enter directory path: ")
    files = get_files(directory)

    method = input("Choose sorting method (quicksort/mergesort/heapsort): ").lower()
    by = input("Sort by (name/size/type/date): ").lower()

    sorted_files = sort_files(files, method, by)
    print("\nSorted files:")
    for f in sorted_files:
        print(f"{f['name']}, Size: {f['size']}, Type: {f['type']}, Date: {f['date']}")

    search_name = input("\nEnter file name to search: ").lower()
    # Must sort by name for binary search
    sorted_by_name = sort_files(files, method, 'name')
    result = binary_search(sorted_by_name, search_name, key=lambda x: x['name'].lower())
    if result:
        print("Found file:", result)
    else:
        print("File not found.")