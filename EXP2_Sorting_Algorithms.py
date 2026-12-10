import time

# Bubble Sort
def bubble_sort(arr):
    n = len(arr)
    comparisons = 0
    swaps = 0

    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            comparisons += 1

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                swapped = True

        if not swapped:
            break

    return arr, comparisons, swaps


# Quick Sort
def quick_sort(arr):
    comparisons = [0]
    swaps = [0]

    def partition(low, high):
        pivot = arr[high]
        i = low - 1

        for j in range(low, high):
            comparisons[0] += 1

            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                swaps[0] += 1

        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        swaps[0] += 1

        return i + 1

    def sort(low, high):
        if low < high:
            pi = partition(low, high)
            sort(low, pi - 1)
            sort(pi + 1, high)

    sort(0, len(arr) - 1)

    return arr, comparisons[0], swaps[0]


# Main Function
def main():

    print("SORTING ALGORITHMS")
    print("---------------------------")

    n = int(input("Enter number of elements: "))

    if n <= 0:
        print("Please enter a positive number.")
        return

    arr = []

    print("Enter array elements:")

    for i in range(n):
        element = int(input())
        arr.append(element)

    print("\nOriginal Array:", arr)

    print("\nChoose Sorting Method:")
    print("1. Bubble Sort")
    print("2. Quick Sort")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = arr.copy()

        start = time.perf_counter()
        sorted_arr, comparisons, swaps = bubble_sort(data)
        end = time.perf_counter()

        print("\nSorting Method: Bubble Sort")

    elif choice == 2:
        data = arr.copy()

        start = time.perf_counter()
        sorted_arr, comparisons, swaps = quick_sort(data)
        end = time.perf_counter()

        print("\nSorting Method: Quick Sort")

    else:
        print("Invalid choice!")
        return

    print("Sorted Array:", sorted_arr)
    print("Number of Comparisons:", comparisons)
    print("Number of Swaps:", swaps)
    print("Execution Time:", end - start, "seconds")


if __name__ == "__main__":
    main()
