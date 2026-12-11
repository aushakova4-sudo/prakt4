with open("input.txt", "r", encoding="utf-8") as infile:
    lines = infile.readlines()
word = ""
for line in lines:
    if line.strip() != "":
        word += line[0]
with open("output.txt", "w", encoding="utf-8") as outfile:
    outfile.write(word)