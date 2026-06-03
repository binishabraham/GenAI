
def find_duplicate(nums):
    print("finding duplicate early exit")
    prev_map = set()
    for num in nums:
        if num in prev_map:
            return True;
        else:
            prev_map.add(num)
    return False


def find_dup_oneline(nums):
    print("finding duplicate one line approach")
    if len(nums) != len(set(nums)):
        print("Array contains duplicates")
    else:
        print("Array doesn't contains duplicates")

def main():
    print("starting main")
    nums1 = [2,5,3,4,7,8,4]
    nums2 = [2,5,3,4,7,8,]
    find_dup_oneline(nums1)
    find_dup_oneline(nums2)
    print(find_duplicate(nums1))
    print(find_duplicate(nums2))

if __name__ == "__main__":
    main()