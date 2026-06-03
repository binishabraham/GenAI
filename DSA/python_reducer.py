# Reducer code read file file_map_output.txt
import sys

def reducer(file):
    print("Inside reducer")
    current_words = {}
    current_count = 0
    with open(file,"r",encoding="utf8") as f:
        for line in f:
            #print(line)
            word,count = line.strip().split('\t', 1)
            #count = 1
            if word in current_words:
                current_words[word]=current_words[word]+1
            else:
                current_words[word]=1
    print(current_words)



def main():
    print("Inside main")
    reducer_file = "file_map_output.txt"
    reducer(reducer_file)

if __name__ == "__main__":
    main()

