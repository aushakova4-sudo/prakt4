try:
    with open("input.txt", "r", encoding="utf-8") as infile:
        lines = infile.readlines()
    a = int(lines[0].strip())
    b = int(lines[1].strip())
    c = int(lines[2].strip())
    result = a / b + с
    with open("output.txt", "w", encoding="utf-8") as outfile:
        outfile.write(str(result))
except ZeroDivisionError:
    with open("output.txt", "w", encoding="utf-8") as outfile:
        outfile.write("division by 0")
except ValueError:
    with open("output.txt", "w", encoding="utf-8") as outfile:
        outfile.write("data error")