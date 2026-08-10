class Stack:
    # LIFO
    def __init__(self):
        self.stack = []

    def isEmpty(self):
        return len(self.stack) == 0
    
    def push(self, item: any):
        return self.stack.append(item)

    def pop(self):
        return self.stack.pop()

    def peek(self):
        lastElement = self.stack[-1]
        return lastElement
    
    def lookup(self, target: any):
        return target if target in self.stack else f"{target} Not Found."

    def search(self, target: any):
        if target in self.stack:
            return -self.stack.index(target) + len(myStack.stack)
        else: 
            return f"{target} Element Not Found"

myStack = Stack()

# myStack.push("minecraft")
# myStack.push("skyrim")
# myStack.push("DOOM")
# myStack.push("borderlands")
# myStack.push("FFVII")
# print(myStack.search("DOOM"))

# print(myStack.stack)


class Queue:
    #FIFO
    def __init__(self):
        self.queue = []

    def add(self, item): #enqueue
        return self.queue.append(item)
    
    def remove(self): #dequeue
        return self.queue.remove(self.queue[0])
    
    def peek(self):
        return self.queue[0]

    def isEmpty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)

    def contains(self, contain):
        return True if contain in self.queue else False

myQueue = Queue()

# myQueue.add("karen")
# myQueue.add("noice")
# myQueue.add("good")

# myQueue.remove()

# print(myQueue.isEmpty())
# print(myQueue.peek())
# print(myQueue.size())
# print(myQueue.contains("go"))
# print(myQueue.queue)



class LinkedList:
    def __init__(self):
        self.linkedList = []

    def push(self, item: any):
        return self.linkedList.append(item)

    def first():
        pass

    def last():
        pass
    
    def add(self, index: int, item: any):
        return self.linkedList.insert(index, item)

    def remove(self, target):
        return self.linkedList.remove(target)


myLinkedList = LinkedList()

# myLinkedList.push("A")
# myLinkedList.push("B")
# myLinkedList.push("C")
# myLinkedList.push("D")
# myLinkedList.add(4, "E")
# myLinkedList.remove("E")
# print(myLinkedList.linkedList)


def addUp(n: int):
    sum = 0
    for i in range(n):
        sum += i
    return sum

# print(addUp(1000))


linSearchArray = [1,9,6,4,2,59,21,4]

def linearSearch(array: [], value: int) -> str:
    for i in range(len(array)):
        if array[i] == value: 
            return f"Element found at index: {i}"
    return f"{value} Not Found"
print(linearSearch(linSearchArray, 6))


binSearchArray = [1, 6, 3, 9, 2, 4, 10, 5, 7, 8]

def binarySearch(array: [], target: int):
    array.sort()
    low = 0
    high = len(array) - 1
    while low <= high:
        middle = low + (high - low) // 2
        value = array[middle]
        print("middle: ", middle)
        if target > value: low = middle + 1
        elif target < value: high = middle - 1
        else: return f"found element at index: {middle}" 


binarySearch(binSearchArray, 1)