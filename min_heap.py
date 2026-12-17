class Kheap:
    def __init__(self,k, userList): #store the list that user gave, and the max number of childs
        self.k = k
        self.list = [userList]
        
    def findParent(self,i):
        return (i-1) // self.k  #return parent formula

    def findChild(self,i, child_number):    #return from firs to last child formula
        return self.k * i + child_number
