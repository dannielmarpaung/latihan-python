# array 1 dimensi
# name = ["bapak", "david", "ruhi", "mamak"]

# print(name[0])  
# print(name[1])  
# print(name[2])  
# print(name[3])  


# array 2 dimensi
# student = [["NIM","NAME1"],
#             ["001","David"],
#               ["002","Ruhi"],
#               ["003","Mamak"]]
# print(student[3][1])    
# print(student[0][0])    


# array 3 dimensi
# data = [[[1,2,3],[4,5,6],[7,8,9]],
#         [[10,11,12],[13,14,15],[16,17,18]]]
# print(data[1][2][2]) 
# print(data[0][1][0]) 



#4 array application: info tentang array
# arr = [[1, 2, 3], [4, 2, 5]]

# print("Array is of type: ", type(arr))
# print("No. of dimensions: ", len(arr))
# print("Shape of array: ", (len(arr), len(arr[0])))

# array_size = 0
# for row in arr:
#     array_size += len(row)
# print("Size of array: ", array_size)

# print("Array stores elements of type: ", type(arr[0][0]))


#5 appent
# arr = [1, 8, 3, 3, 5]
# arr.append(7)
# print(arr)        # [1, 8, 3, 3, 5, 7]

# append vs extend
# x = [1, 2, 3, 4, 5]
# x.append(100)
# print(x)          # [1, 2, 3, 4, 5, 100]

# y = ["a", "b", "c", "d", "e"]
# y.extend(x)
# print(y)          # ['a', 'b', 'c', 'd', 'e', 1, 2, 3, 4, 5, 100]


# 6 insert
# thislist = ["apple", "banana", "cherry"]
# thislist.insert(1, "orange")
# print(thislist)   # ['apple', 'orange', 'banana', 'cherry']

# 7. delete
# buah = ["apel", "melon", "nanas"]
# buah.pop(0)                # hapus berdasarkan INDEKS
# print(buah)                # ['melon', 'nanas']

# sayur = ["sawi", "terong", "timun"]
# sayur.remove("terong")     # hapus berdasarkan NILAI
# print(sayur)               # ['sawi', 'timun']



