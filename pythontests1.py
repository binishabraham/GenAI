#Remove duplicates from a sorted array
def removeDuplicates(array) :
    insertPos = 1
    sizeOfAr = len(array)
    new_array = []
    new_array.append(array[0])
    #print(f"length of new_array: {len(new_array)}")
    for i in range(1,sizeOfAr):
        #new_array = []
        #print("test")
        if array[i-1] != array[i]:
            array[insertPos] = array[i]
            new_array.append(array[i])
            #print(f"length of new_array: {len(new_array)}")
            insertPos+=1
    #new_array[insertPos-1] = array[insertPos-1]
    return insertPos,new_array
print(f"No of elemets in the array after removing duplicates: {removeDuplicates([1])[0]} new array: {removeDuplicates([1])[1]}") 

print(f"No of elemets in the array after removing duplicates: {removeDuplicates([1,1])[0]} new array: {removeDuplicates([1,1])[1]}")

print(f"No of elemets in the array after removing duplicates: {removeDuplicates([1,1,1])[0]} new array: {removeDuplicates([1,1,1])[1]}")

print(f"No of elemets in the array after removing duplicates: {removeDuplicates([1,2])[0]} new array: {removeDuplicates([1,2])[1]}")

print(f"No of elemets in the array after removing duplicates: {removeDuplicates([1,2,3])[0]} new array: {removeDuplicates([1,2,3])[1]}")
print(f"No of elemets in the array after removing duplicates: {removeDuplicates([1,2,3,4,4])[0]} new array: {removeDuplicates([1,2,3,4,4])[1]}")
print(f"No of elemets in the array after removing duplicates: {removeDuplicates([1,2,3,4,4,5,5,6,6,6,7,7,8,8,8,8])[0]} new array: {removeDuplicates([1,2,3,4,4,5,5,6,6,6,7,7,8,8,8,8])[1]}")
