c = int(input("How many elements: "))

list1 = []

for i in range(c):
    list1.append(int(input("Enter the element: ")))

list2 = []

for i in list1:
    if i % 2 != 0:
        list2.append(i)

print("List after removing even numbers:", list2)
