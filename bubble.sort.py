def bubbleSort(array):

    for i in range(len(array)):

        for j in range(0, len(array) - i - 1):

            if array[j] > array[j + 1]:

                temp = array[j]

                array[j] = array[j + 1]

                array[j + 1] = temp


array = [45, 12, 89, 3, 56, 78, 1, 90, 23, 67, 34, 10, 5, 99, 41]

bubbleSort(array)

print(array)