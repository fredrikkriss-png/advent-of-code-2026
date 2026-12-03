with open("day3/input.txt", "r") as file:
    content = file.read()

grid = content.splitlines()
total_count_of_normal_squares: int = 0
total_count_of_rotating_squares: int = 0
total_count_of_squares: int = 0

def count_squares(i,j):
    #her finner vi alle kvadrater for et spesifikt tre med andre tre som ligger til høyre i griden DEL 1
    count_of_squares=0

    for k in range(j+1, len(grid)):
        if grid[i][k] == "#":
            distance = k-j
            if i+distance < len(grid) and grid[i+distance][j+distance] == "#" and grid[i+distance][j] == "#":
                print("square found")
                count_of_squares += 1    
    global total_count_of_normal_squares
    total_count_of_normal_squares += count_of_squares
            
def count_rotating_squares(i,j):
    for k in range(i+1, len(grid)):
        for l in range(j+1, len(grid[i])):
            if grid[k][l] == "#":
                b = k-i
                z = l-j
                if (i+z<len(grid) and j-b>=0 and i+b+z<len(grid) and j+z-b>=0)and((grid[i+z][j-b]) == "#" and (grid[i+b+z][j+z-b]) == "#"):
                    global total_count_of_rotating_squares
                    total_count_of_rotating_squares += 1

for i in range(len(grid)):
    count_of_trees =0
    for j in range(len(grid[i])):
        if grid[i][j] == "#":
            count_squares(i,j)
            count_rotating_squares(i,j)

print("Total count of normal squares: ", total_count_of_normal_squares)
print("Total count of rotating squares: ", total_count_of_rotating_squares)
print("Total count of squares: ", total_count_of_normal_squares + total_count_of_rotating_squares)