all: list[str] = list()
unique: list[str] = list()
mapping: dict[str, int] = dict()


with open("day1/input.txt", "r") as file:
    content = file.read()
    for each in content.splitlines():
        all.append(str(each))

for each in all:
    if each not in unique:
        unique.append(each)
        
for each in unique:
    count=0
    for each2 in all:
        if each ==each2:
            count+=1
    mapping[each] = count

#DEL 1
for key, value in mapping.items():
    if value>5:
        print(f"{key} appears {value} times")

print(106*890*643)
#DEL 2
for key, value in mapping.items():
    if value<=2:
        print(f"{key} appears {value} times")

print(879*819*704)


