def new_func():
    print(f"From new func %d",10)

def main():
    print("Hello world")

if __name__== "__main__":
    main()
elif __name__=="__new_func__":
    new_func()


class employee:
    def __init__(self,name,age):
        self.name = name
        self.age=age
    def sing(self,song):
        print(f" { self.name} singing {song}")

binish = employee("Binish",42)


print(binish.name)
print(binish.sing("ABCDE"))


    

        