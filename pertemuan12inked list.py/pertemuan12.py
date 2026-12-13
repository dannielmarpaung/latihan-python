#create node
class node:
    def __init___(self,data):
        self.data = data
        self.next = None

#first = node(5173)
#print(first.data)

class singlelinkedlist:
    def __init__(self):
        self.head = None 

linkedlist =singlelinkedlist()
linkedlist.head=node("algoritma pemrograman")
print(linkedlist.head.data)

class linkedlist:
    def __init__(self):
        self.head = None
        self.size = 0

    def append(self,data):
        neewnode = node(data)
        if(self.head == None):
            self.head =neewnode
        else:
            current = self.head
            while current.next is not None:
                current=current.next
            current.next = neewnode
        self.size +=1
# membuat objek linkedlist
daftar_data = linkedlist()
daftar_data.append("algoritma pemrograman")
daftar_data.append("struktur data")
daftar_data.append("syalala~")

# mengecek isi dan ukuran data
print("data pertama:", daftar_data.head.data)
print("data kedua:", daftar_data.head.next.data)
print("data ketiga:", daftar_data.head.next.next.data)
print("total data:", daftar_data.size)

