arr = []
total = 0

with open("src/day06/input.txt") as f:
    for line in f:
        line = line.split()
        if line[0] == "+" or line[0] == "*":
            for operator in range(0, len(line)):
                if line[operator] == "+":
                    for row in arr:
                        total += int(row[operator])
                elif line[operator] == "*":
                    local_total = int(arr[0][operator])
                    for row in arr[1:]:
                        local_total *= int(row[operator])
                    total += local_total
        else:
            arr.append(line)

print(total)
    