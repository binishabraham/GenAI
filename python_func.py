class pyco:
    def __init__(self,name,age,address):
        self.name = name
        self.age = age
        self.address = address
    def print_details(self):
        print(f" Details: Name: {self.name} Age: {self.age} Address: {self.address}")


def main():
    pyco_instance = pyco("Binish","45","ABCDE")
    pyco_instance.print_details()
    # reading file
    with open("sentiment_text","r",encoding="utf-8") as f:
        print(f.read())

    

if __name__ == "__main__":
    print("Inside main")
    main()

    


    
