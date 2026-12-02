waypoint = "roygbv"

list_of_characters=[]
new_list_of_characters=[]



with open("day2/input.txt", "r") as file:
    content = file.read()
    list_of_characters=list(content)

for i in range(len(waypoint)):

    for char in list_of_characters:
        if char == waypoint[0-i%6]:
            new_list_of_characters.append(char)



### new_list_of_characters er nå den nye rekkefølgen som skal brukes
last_position=0
position=0
count=0
for char in new_list_of_characters:
    last_position=position
    if char == "r":
        position=0
    if char == "o":
        position=1
    if char == "y":
        position=2
    if char == "g":
        position=3
    if char == "b":
        position=4
    if char == "v":
        position=5

    
    if(position-last_position) <0:
        count+=((position-last_position)+6)
    elif(position-last_position) == 0:
        count+=6
    else:
        count+=(position-last_position)
    
    print(char)
    print(count)