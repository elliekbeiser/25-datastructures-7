class DoctorNode:
    def __init__(self,value):
        self.value = value
        self.left = None
        self.right = None

class DoctorTree:
    def __init__(self):
        self.root = None

    def insert(self, doctor_name, new_value, side, current_node = None):
        if self.root is None:
            print("There are no current head doctors. Add a head doctor")
            return
        if current_node is None:
            current_node = self.root
        if current_node.value == doctor_name:
            if side == "left" and current_node.left is None:
                current_node.left = DoctorNode(new_value)
                print(f"{new_value} added under {doctor_name} on the left")
                return True
            elif side == "right" and current_node.right is None:
                current_node.right = DoctorNode(new_value)
                print(f"{new_value} added under {doctor_name} on the right")
                return True
            else:
                if side != "left" and side != "right":
                    print(f"{side} is not valid, please indicate left or right")
                else:
                    print(f"The {side} position under {doctor_name} is occupied, please try again")
                
                return False
        found_left = False
        found_right = False
        if current_node.left:
            found_left = self.insert(doctor_name, new_value, side, current_node.left)
        if current_node.right:
            found_right = self.insert(doctor_name, new_value, side, current_node.right)
        if not (found_left or found_right):
            if current_node == self.root:
                print(f"'{doctor_name}' not found in the tree")

    def preorder(self, node):
        if node is None:
            return []
        '''
        after the base case result is set to list of values 
        and then continuously added to the result list is the
        preorder left to right to then return the result list
        root-left-right aka top-down-over
        '''
        result = [node.value]
        result += self.preorder(node.left)
        result += self.preorder(node.right)
        return result

    def inorder(self, node):
        if node is None:
            return []
        '''
        similar to preorder, once the base case is passed the
        function to traverse continues... result is set to an 
        empty list, continuously added to list is left to append
        these results to reesult list and then do the same for the 
        right side
        left-root-right aka bottom-up-down (this is in order!)
        '''
        result = []
        result += self.preorder(node.left)
        result.append(node.value)
        result += self.preorder(node.right)
        return result
    
    def postorder(self, node):
        if node is None:
            return []
        '''
        after base case, result is an empty list once again but 
        this is now adding the left, the right, and then the root
        to the result list
        left-right-root aka bottom-over-top (post-after root is traversed first)
        '''
        result = []
        result += self.preorder(node.left)
        result += self.preorder(node.right)
        result.append(node.value)
        return result


# Test your DoctorTree and DoctorNode classes here
sirtree = DoctorTree()
sirtree.root = DoctorNode("Dr. Root")
sirtree.insert("Dr. Root", "Dr. DownOnetotheLeft", "left")
sirtree.insert("Dr. Root", "Dr. DownOnetotheRight", "right")
sirtree.insert("Dr. DownOnetotheRight", "Dr. MoreRight", "right")
sirtree.insert("Dr. DownOnetotheRight", "Dr. NowLeft", "left")
print('EDGE CASES')
sirtree.insert("Dr. DownOnetotheRight", "Dr. Toucan", "toucan") #toucan not a side
sirtree.insert("Dr. DoesNotExist", "Dr. NowLeft", "left") 
sirtree.insert("Dr. Root", "Dr. Occupied", "right")

print(sirtree.preorder(sirtree.root))
print(sirtree.inorder(sirtree.root))
print(sirtree.postorder(sirtree.root))

