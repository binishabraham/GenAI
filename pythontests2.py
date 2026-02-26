
print("==== lists and arrays ==========")
import array
a_list = ["Data", "Camp", "Tutorial"]
a_list.append(1)
a_list.append("abcd")
print(f"a_list= {a_list}")
print(f"type(a_list)= {type(a_list)}")


test= array.array("i",[1,2,3])
print(test)
print(test[1])

print("==== tuples==========")
tuple = ("aw","ee",1,"r")
tuple
print(tuple)
print(f" type(tuple)= {type(tuple)}")
print(f"tuple[2]= {tuple[2]}")

tuple[0] = "abc" ### This will throw error
print(tuple)

print("==== tuple comprehension==========")
tuple_data = (i for i in range(1,5))
# Above returns a generator object
print(tuple_data)

