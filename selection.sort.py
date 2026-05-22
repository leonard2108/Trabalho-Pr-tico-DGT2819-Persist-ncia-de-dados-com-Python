array = [45, 12, 89, 3, 56, 78, 1, 90, 23, 67, 34, 10, 5, 99, 41]

for i in range(len(array)):

    menor = i

    for j in range(i + 1, len(array)):

        if array[menor] > array[j]:

            menor = j

    temp = array[i]

    array[i] = array[menor]

    array[menor] = temp

print(array)