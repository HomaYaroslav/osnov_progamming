from matplotlib.pylab import append
import ctypes
import timeit
Initial_Capacity=3

class DynamicArray:
    def __init__(self):
        self.capacity=Initial_Capacity
        self.data=(self.capacity * ctypes.py_object)()
        self.length=0

    def append(self, item):
        if self.capacity == self.length:
            self.capacity = self.capacity * 2
            new_data = (self.capacity * ctypes.py_object)()

            

            for i in range(self.length):
                new_data[i] = self.data[i]

            self.data = new_data

            self.capacity = self.capacity

        self.data[self.length] = item
        self.length+=1


    def get(self, index):
        if self.length <= index:
         raise IndexError(f"Index {index} out of range")
        return self.data[index]
    
def arraybenchmark():
    arr=DynamicArray()
    for i in range(100000):
        arr.append(i)
   

if __name__ == "__main__":
    time = timeit.timeit(arraybenchmark, number=1)
    print(time)
    arr=DynamicArray()
    arr.append(5)
    arr.append(10)
    arr.append(11)
    arr.append(12)
    arr.append(13)
    print(arr.get(0))
    print(arr.get(1))
    print(arr.get(2))
    print(arr.get(3))
    print(arr.get(4))

###завдання по d_arrey - додаткове
class DynamicArray(DynamicArray):  
    def __init__(self):
        super().__init__()
        self.resize_count = 0  

    def append(self, item):
        if self.capacity == self.length:
            self.capacity = self.capacity * 2
            new_data = (self.capacity * ctypes.py_object)()

            for i in range(self.length):
                new_data[i] = self.data[i]

            self.data = new_data
            self.resize_count += 1 

        self.data[self.length] = item
        self.length += 1

   
    def __getitem__(self, index):
        return self.get(index)

    def __setitem__(self, index, value):
        if index >= self.length or index < 0:
            raise IndexError(f"Index {index} out of range")
        self.data[index] = value

   
    def __len__(self):
        return self.length

   
    def __iter__(self):
        for i in range(self.length):
            yield self.data[i]

    
    def unused_space(self):
        return self.capacity - self.length


arr = DynamicArray()
arr.append(5)
arr.append(10)
arr.append(11)
arr.append(12)
arr.append(13)

print(len(arr))        
print(arr[2])           
arr[2] = 100
print(arr[2])          

for val in arr:
    print(val)          
print("Resize operations:", arr.resize_count)
print("Unused elements:", arr.unused_space())
