class Patient:
   def __init__(self, description, urgency):
       self.description = description
       self.urgency = urgency
    # urgency 1 to 10 , 1 most urgent
    
class MinHeap:
    def __init__(self):
        self.data = []

    def heapify_up(self, index):
        while index > 0:
            # parent index for current child index
            parent_index = (index - 1) // 2
            current_patient = self.data[index]
            parent_patient = self.data[parent_index]
            # check if piority value is smaller than parent, if so then move it up the list
            if current_patient.urgency < parent_patient.urgency:
                # swap items position
                temp = self.data[index]
                self.data[index] = self.data[parent_index]
                self.data[parent_index] = temp
                index = parent_index
            else:
                break

    def heapify_down(self, index):
        left = 2 * index + 1
        right = 2 * index + 2
        smallest = index # assumes current index has smallest priority
        # compare left against smallest
        if left < len(self.data) and self.data[left].urgency < self.data[smallest].urgency:
            smallest = left
        if right < len(self.data) and self.data[right].urgency < self.data[smallest].urgency:
            smallest = right
        # otherwise swap and continue
        if smallest != index:
            temp = self.data[index]
            self.data[index] = self.data[smallest]
            self.data[smallest] = temp
            self.heapify_down(smallest)

    def insert(self, patient):
        self.data.append(patient)
        self.heapify_up(len(self.data) - 1)

    def print_heap(self):
        print("\nCurrent Patients")
        for patient in self.data:
            print(f"-{patient.description} (Priority: {patient.urgency})")

    def peek(self):
        if self.data:
            return self.data[0]
        return None

    def remove_min(self):
        if not self.data:
            return None
        if len(self.data) == 1:
            return self.data.pop()
        min_value = self.data[0] # get the min value
        self.data[0] = self.data.pop() # last item as root
        self.heapify_down(0) # restore heap order
        return min_value 


# Test your MinHeap class here including edge cases
test = MinHeap()
test.print_heap()
result = test.remove_min()
print(result)
result = test.peek() 
print(result)


test.insert(Patient("Zak", 5))
test.insert(Patient("Jack", 1))
test.insert(Patient("Huck", 3)) # this will stay here because code only requires children to be less important than parent
test.print_heap()

test.remove_min()
test.print_heap()

test.insert(Patient("John", 3))
test.insert(Patient("Jane", 3)) 
test.print_heap() # pushes Zak down

heap = MinHeap()
heap.insert(Patient("C", 10))
heap.insert(Patient("B", 5)) # prints 1,10,5 at first but when removed, reorders itself, urgency still attended to!
heap.insert(Patient("A", 1))
heap.print_heap()

heap.remove_min()
heap.print_heap()