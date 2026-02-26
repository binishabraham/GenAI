import sys
class CoinCheck:
    __coins = []
    __sum_amt = int
    def __init__(self,coin_list,sum_am):
        self.__coins = coin_list
        self.__sum_amt = sum_am
       #print("Coin List",self.__coins)

    def getCombinationCount(self):
        print("Inside getCombinationCount",self.__coins)
        self.__coins.sort(key=int,reverse=True)
        print("Inside getCombinationCount Sorted:",self.__coins)
        result_count = 0
        for i in range(len(self.__coins)):
            sum_inside = 0
            j = i+1
            while sum_inside < self.__sum_amt and j<=len(self.__coins):
                sun_inside += self.__coins[j]
                j+=1
                print('j=',j)
            if sum_inside == self.__sum_amt:
                result_count+=1
            print('i=',i)
        return result_count
    
def solve_coin_change(denominations, amount):
    solution = [0] * (int(amount) + 1)
    print(solution)
    solution[0] = 1
    for den in denominations:
        print("den=",den)
        for i in range(int(den), int(amount) + 1):
            print("i= ",i)
            solution[i] += solution[i - int(den)]
            print(solution)

    return solution[len(solution) - 1]

denominations = [1,2,5]
amount = 5


def main(list_coins,sum_amt):
    print("Received list: ",list_coins)
    #coinclass = CoinCheck(list_coins,sum_amt)
    #no_of_ways = coinclass.getCombinationCount()
    #print("No of ways = ",no_of_ways)
    print("Result = ",solve_coin_change(list_coins,sum_amt))

if __name__ == "__main__":
    if len(sys.argv) !=3:
        print("Wrong number of arguments")
    else:
        list_coins = (sys.argv[1]).split(',')
        sum = sys.argv[2]
        main(list_coins,sum)

# [1, 2, 5] , Generate 5, Result 4

# 3474303624