def number_combination_order(array):
    number = len(array)
    for i in range(2 ** number):
        subset = []

        for j in range(number):
           if i & (1 << j):
               subset.append(array[j])

        print(subset)
       
size = int(input("Enter the size of array:"))
array = []

for i in range(size):
    array.append(int(input("Enter the element: ")))

number_combination_order(array)