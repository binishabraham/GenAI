import copy

## Testing deep copy and shallow copy
original_list = [1, 2, [3, 4]]
shallow_copied_list = original_list.copy()

print(shallow_copied_list)

### Following will not update
shallow_copied_list[0] = 200
print(shallow_copied_list)
print(original_list)

### Create one with deepcopy
deep_copied_list = copy.deepcopy(original_list)
print(deep_copied_list)

### Following will update
deep_copied_list[1] = 15
print(original_list)