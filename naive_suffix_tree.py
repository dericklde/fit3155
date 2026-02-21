class Suffix_Tree():
    def __init__(self, input_string):
        self.input_string = input_string + '$'      # make end char unique
        self.root = Node()

    def build_tree(self):
        for i in range(len(self.input_string)):
            pass

    def lookup(self):
        pass
    
class Node():
    def __init__(self):
        self.child = {}

class Edge():
    def __init__(self):
        pass