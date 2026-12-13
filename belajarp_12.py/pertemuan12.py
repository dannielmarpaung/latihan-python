# class node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None

# a = node (4)    #sambungkan manual
# b = node (6)    #4
# c = node (8)    #6
# a.next = b
# b.next = c
# print(a.data)
# print(a.next.data)
# print(a.next.next.data)

class node:
    def __init__(self, data):
        self.data = data
        self.next = None

a = node(4)
b = node(6)
c = node (8)

a.next = b
b.next = c


a = node(4)
b = node(6)
c = node(8)

a.next = b
b.next = c

print(a.data)
print(a.next.data)
print(a.next.next.data)
print(c.next)