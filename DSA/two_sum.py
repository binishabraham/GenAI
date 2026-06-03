def two_num_sum(nums, target):
    print("Finding target present in array")
    prev_map = {}
    for i,num in enumerate(nums):
          #print(i,num)
          diff = target - num
          if diff in prev_map:
                return[prev_map[diff],i]
          else:
                prev_map[num] = i
    return[]


def two_num_sum_brut(nums,target):
      print("Using brute force Finding target present in array")
      for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                  target - nums[i] == nums[j]
                  return [i,j]


def main():
      print("inside main")
      array_numbers = [3,4,6,2,7,8,2]
      target = 7
      res1 = two_num_sum(array_numbers,target)
      print(res1)
      res2 = two_num_sum_brut(array_numbers,target)
      print(res2)
    


if __name__ == "__main__":
        main()