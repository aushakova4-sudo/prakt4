with open("input.txt", "r", encoding="utf-8") as infile:
    text = infile.read()
text_upper = text.upper()
with open("output.txt", "w", encoding="utf-8") as outfile:
    outfile.write(text_upper)