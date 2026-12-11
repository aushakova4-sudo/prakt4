with open("input.txt", "r", encoding="utf-8") as infile:
    lines = infile.readlines()
try:
    N = int(lines[0].strip())
    sen = len(lines) - 1
    if sen == N:
        result = "YES"
    else:
        result = "NO"
except ValueError:
    result = "ERROR"
with open("output.txt", "w", encoding="utf-8") as outfile:
    outfile.write(result)