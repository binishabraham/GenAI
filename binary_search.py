
import sys
## Iterative method to perform binary search
class BinarySearchClass:
    def __init__(self,array_list,search_item):
        print("===Initializing===")
        self.items = array_list
        self.find_item = search_item
    def print_details(self):
        print(f" Entered items: {self.items}")
        print(f"Item to search: {self.find_item}")
    

    def binary_search_iterative(self):
        print("***Inside binary_search_iterative iterative***")
        left, right = 0,len(self.items)-1
        while(left<=right):
            mid = left+(right-left)//2
            if(self.items[mid] == self.find_item):
                print(f"Found {self.find_item} at location {mid}")
                return mid
            elif(self.find_item < self.items[mid]):
                right = mid-1
            else:
                left = mid+1
        return -1
    
    def binary_search_recursive(self, left=0, right=None):
        print("+++ Inside binary_search_recursive")
        if right is None:
            right = len(arr) - 1
        if(left>right):
            return -1
        mid = (left+right)//2
        if self.items[mid] == self.find_item:
            return mid
        elif self.items[mid] < self.find_item:
            return self.binary_search_recursive(self,mid+1,right)
        else:
            return self.binary_search_recursive(self,left,mid-1)




### Define Main method
def main(search_algo):
    print("Inside main")
    # create an object
    bsclass = BinarySearchClass([2, 5, 8, 12, 16, 23, 38, 56, 72, 91],56)
    bsclass.print_details()
    if search_algo == "binary_search_iterative":
        result = bsclass.binary_search_iterative()
    elif search_algo == "binary_search_recursive":
        result = bsclass.binary_search_recursive([2, 5, 8, 12, 16, 23, 38, 56, 72, 91],56)
    else:
        print("Wrong algorithm provided")
        sys.exit()
    if result == -1:
        print(f" Item {bsclass.find_item} not preent in {bsclass.items}")
    else:
        print(f"Item {bsclass.find_item} present in {bsclass.items} at {result}")



### Call main method if independent class
if(__name__== "__main__"):
    main(sys.argv[1])
