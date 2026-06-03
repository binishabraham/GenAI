
def prod_array_except_self_brute(nums):
    print("inside prod_array_except_self bruteforce")
    n = len(nums)
    result = [1]*n
    for i in range(n):
        for j in range(n):
            if i != j:
                result[i] *= nums[j]

    return result;

def prod_array_except_self(nums):
    print("inside prod_array_except_self")
    n = len(nums)
    res = [1]*n
    # for left part
    prefix = 1
    for i in range(n):
        res[i]=prefix
        prefix *= nums[i]
    
    # for right part
    postfix = 1
    for i in range(n-1, -1,-1):
        res[i] *= postfix
        postfix *= nums[i]

    return res



def main():
    print("inside main")
    nums1 = [3,2,6,1,4]
    print("result = ",prod_array_except_self_brute(nums1))
    print("result = ",prod_array_except_self(nums1))
    nums2 = []
    print("result = ",prod_array_except_self_brute(nums2))
    print("result = ",prod_array_except_self(nums2))

if __name__ == "__main__":
    main()