filename = input("Enter the file name: ")

file = open(filename, "r")
text = file.read()
file.close()

words = text.lower().split()

unique = set()
counts = {}

for word in words:
    word = word.strip(".,!?;:\"'()[]{}-")
    if word != "":
        unique.add(word)
        counts[word] = counts.get(word, 0) + 1

print()
print("Unique words:")
for word in sorted(unique):
    print(word, "-", counts[word])

print()
print("Total words:", sum(counts.values()))
print("Unique word count:", len(unique))
