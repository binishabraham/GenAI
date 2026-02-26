### Define a class and main method which can take positional and keyword arguments
import sys
class ArgumentCheck:
    def __init__(self,name,age,scores):
        self.name = name
        self.age = age
        self.score1 = 10
        self.score2 = 20
        self.score3 = 30
    def totalscore(self):
        return self.score1+self.score2+self.score3


def main(name,age, **kwargs):
    print(**kwargs)
    print("Inside main")
    # Create an object
    name = sys.argv[0]
    age = sys.argv[1]
    scores=[]
    for k,v in kwargs.items():
        v = kwargs.split("=")[1]
        scores.append(v)
    print(f"Values in main Name: {name} Age {age} ")
    print(f"Values in main Name: {name} Age {age} Score1: {scores[0]} Score2: {scores[1]} Score3: {scores[2]}")

    arg_check = ArgumentCheck(name ,age,scores)
    total_score = arg_check.totalscore()
    print(f"Total score for {name} is {total_score} ")


if __name__=="__main__":
    if len(sys.argv) < 3:
        raise SyntaxError("Not enough args")
    elif len(sys.argv) != 3:
        main(sys.argv[1], sys.argv[2], *sys.argv[3:])
 