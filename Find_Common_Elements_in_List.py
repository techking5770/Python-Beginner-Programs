list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

common_elements = []

for num in list1:
    if num in list2:
        common_elements.append(num)

print("Common Elements:", common_elements)