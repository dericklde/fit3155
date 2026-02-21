class Suffix_Tree():
    def __init__(self, input_string):
        self.input_string = input_string
        self.root = Node()
    
class Node():
    def __init__(self):
        self.child = {}