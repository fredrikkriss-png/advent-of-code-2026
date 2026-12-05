import itertools
input="[/3] [1->9] [1] [*5] [6] [bksp] [0->8] [oct] [*7]"
list_of_buttons=input.split(" ",)
display="0"
sum_of_all_distinct_numbers=0
for i in range(len(list_of_buttons)):
    list_of_buttons[i]=list_of_buttons[i][1:-1]

def button_logic(button, display):
    new_display=""
    if len(button) ==1:
        new_display=display
        if display =="0":
            new_display=button[0]
            return new_display
        else:
            new_display+=button[0]
            return new_display
    if button == "bksp":
        if len(display)==1:
            new_display="0"
            return new_display
        else:
            new_display = display[:-1]
            return(new_display)
    if button[0] =="/":
        new_display=int(display)//int(button[1])
        return str(new_display)
    if button[0] =="*":

        new_display=int(display)*int(button[1])
        return str(new_display)
    if button =="oct":
        new_display =(oct(int(display))[2:])
        return new_display
    if button[1] =="-" and button[2]==">":
        new_display=display

        slist = list(new_display)
        for i, c in enumerate(slist):
            if slist[i] == button[0]:
                slist[i] = button[3]
        new_display = ''.join(slist)
        return new_display

list_of_uniqe_values=[]

start_knapper = ["1", "6", "0->8"]

#bare startknapper
now=[]
for knapp in start_knapper:
    ny = button_logic(knapp, "0")
    if int(ny) <9999:
        list_of_uniqe_values.append(ny)

#sjekke videre med nye knapper utover startverdiene:
for i in range(2, 13):
    new_values =[]
    neste= list(list_of_uniqe_values)
    for verdi in neste:
        for knapp in list_of_buttons:
            ny=button_logic(knapp, verdi)
            if ny not in list_of_uniqe_values and int(ny)<=9999:
                list_of_uniqe_values.append(ny)
                
    



for each in list_of_uniqe_values:
    sum_of_all_distinct_numbers+=int(each)

print(sum_of_all_distinct_numbers)

