# This program reads a file
# Execution python_mapper.py | sort | python_reducer.py
import sys
# Read file
def read_file(filename):
    with open("file_for_map_red.txt",'r',encoding='utf8') as file:
        lines = [line.strip() for line in file]
    return lines

def mapper(content):
    print("Inside mapper")
    with open("file_map_output.txt","w",encoding="utf8") as f:
        for line in content:
            words = line.strip().split(" ")
            for word in words:
                # Output: word tab 1
                #print(f"{word.lower()}\t1")
                f.write(f"{word.lower()}\t1\n")


def main():
    print("Inside main")
    filename = "file_for_map_red.txt"
    total_lines = read_file(filename)
    mapper(total_lines) 

if __name__ == "__main__":
    main()