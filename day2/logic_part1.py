waypoint = "roygbv"
last_position=0
position=0
count=0
list_of_characters=[]
with open("day2/input.txt", "r") as file:
    content = file.read()
    list_of_characters=list(content)
    
#print(waypoint[position%len(waypoint)])


for char in list_of_characters:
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




