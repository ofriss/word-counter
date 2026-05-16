import sys

if len(sys.argv) < 2:
    print("Error: Provide N as an argument (n=how many words).", file=sys.stderr)
    sys.exit(1)

n = None
try:
    n = int(sys.argv[1])
except:
    print("Error: N has to be an integer", file=sys.stderr)
    sys.exit(1)

file_name = input("Enter file name to read: ")

words = {}
try:
    with open(file_name, "r") as file:
        text = file.read().lower()
        for word in text.replace("\n", " ").split():
            if word in words:
                words[word] += 1
            else:
                words[word] = 1
except Exception as e:
    print(f"Error: An error occured while reading file; {e}", file=sys.stderr)
    sys.exit(1)

# [ (word, count), (word, count) ]
most_common = sorted(words.items(), key=lambda item: item[1], reverse=True)
for i in range(n):
    print(f"{most_common[i][0]} with {most_common[i][1]} occurrences")
