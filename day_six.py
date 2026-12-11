from aoc_common import file_dataset_to_string_list
import math
import random

def add_vector(a, b):
    return (a[0] + b[0], a[1] + b[1])

def subtract_vector(a, b):
    return (a[0] - b[0], a[1] - b[1])


def build_grid():
    file = "day_six_dataset.txt"
    data_s = file_dataset_to_string_list(file)
    grid = {}
    for line in data_s:
        p = line.split("-")
        k = p[0]
        v = p[1].split(",")

        if k not in grid.keys():
            grid[k] = set(v)
        else:
            grid.get(k).update(v)

        for l in v:
            if l not in grid.keys():
                grid[l] = set([k])
            else:
                grid.get(l).add(k)
    return grid


def remove_cell_from_grid(grid, cell):
    cells_to_remove = grid.get(cell)

    for c in cells_to_remove:
        grid.get(c).remove(cell)

    del grid[cell]


def get_cells_to_peel(grid):
    cells_to_peel = []
    for c in grid.keys():
        if len(grid.get(c)) < 4:
            cells_to_peel.append(c)
    return cells_to_peel

def sort_outer_cell(a,b, grid):
    if b in grid.get(a):
        return 1
    return -1

def get_next_cell(cell, cell_l, grid):
    random.shuffle(cell_l)

    next_cell = next((c for c in cell_l if cell in grid.get(c)),1)
    return next_cell

def get_outer_cell_coordinates(grid, origin, origin_cell="-1"):
    outer_cells = []
    for c in grid.keys():
        if len(grid.get(c)) < 4:
            outer_cells.append(c)

    #print("Outer shell is the following:")
    #print(outer_cells)

    #print("starting with cell", outer_cells[0])

    co_ordinates = {}
    size = (len(outer_cells) + 4) // 4

    #print("size:", size) 

    x = 0
    y = 0

    #for i in range(0,len(outer_cells)):
    #    print(outer_cells[i], "'s neighbours are", grid.get(outer_cells[i]))

    if origin_cell == "-1":
        corner_idx = next((c for c, cell in enumerate(outer_cells) if len(grid.get(cell)) == 2 ),1)

        corner_c = outer_cells[corner_idx]
        #print("corner idx:", corner_idx, "cell:", corner_c)
    else:
        corner_c = origin_cell
        #print("cell:", corner_c)

    next_cell = get_next_cell(corner_c, outer_cells, grid)

    #print("Next cell from", corner_c, "is", next_cell)

    remaining_cell_l = outer_cells.copy()
    cell_ordered = [corner_c]
    remaining_cell_l.remove(corner_c)


    for i in range(0,len(outer_cells)-1):
        current_cell = cell_ordered[-1]
        cell_ordered.append(get_next_cell(current_cell,remaining_cell_l,grid))
        remaining_cell_l.remove(cell_ordered[-1])

        #print("ordered cells:", cell_ordered)
        #print("remaining cells", remaining_cell_l)


    #print("ordered list:", cell_ordered)

    o_cell_idx = 0
    current_co_ordinate = origin

    #print("First co-ordinate", origin)

    co_ordinates[current_co_ordinate] = cell_ordered[o_cell_idx]

    for side in range(0,4):
        for cell in range(0,size):
            if (cell == 0 or (side == 3 and cell == size-1)):
                continue
            if side == 0:
                vector = (1,0)
            elif side == 1:
                vector = (0,1)
            elif side == 2:
                vector = (-1, 0)
            elif side == 3:
                vector = (0, -1)

            #print("Vector", vector)
            o_cell_idx += 1
            current_co_ordinate = add_vector(current_co_ordinate,vector)
            #print("Current co-ordinate:", current_co_ordinate)
            co_ordinates[current_co_ordinate] =  cell_ordered[o_cell_idx]


    #print(co_ordinates)
    return co_ordinates


def check_for_correct_orientation(t_grid, known_cells):

    anchor_cell, anchor_value = known_cells[0]
    test_cells = []

    for point, val in known_cells:
        for t_point, t_val in t_grid.items():
            if val == t_val:
                test_cells.append((t_point, t_val))


    if len(test_cells) != len(known_cells):
        print("We have a major issue here")


    test_cells.sort(key= lambda t : t[1])

    diff_vectors = []

    for i in range(len(test_cells)):
        diff_vectors.append(subtract_vector(known_cells[i][0],test_cells[i][0]))

    #print(known_cells)
    #print(test_cells)
    #print(diff_vectors)

    if len(set(diff_vectors)) == 1:
        #print("Found the correct orientation")
        #print(known_cells)
        return (True, diff_vectors[0])

    print("Orientation not found")

    return (False, diff_vectors)


def flip_grid(grid):
    f_grid = {}
    for p in grid.keys():
        f_grid[(p[1], p[0])] = grid.get(p)

    return f_grid

def move_grid(grid, vector):
    m_grid = {}
    for p in grid.keys():
        m_grid[add_vector(p, vector)] = grid.get(p)

    return m_grid




def day_six():
    print("Starting Day 6")
    grid = build_grid()
    #print(grid)
    #print("Test, removing 8")
    #remove_cell_from_grid(grid,"8")
    #print(grid)
    print("check pruning")
    #print(get_cells_to_peel(grid))

    search = 1
    while search == 1:
        prunes = get_cells_to_peel(grid)
        for cell in prunes:
            remove_cell_from_grid(grid, cell) 
        
        if len(grid.keys()) == 1:
            search = 0

    #print(grid)
    print("centre cell is:", next(iter(grid)))


    ##Part 2

    grid.clear()
    grid = build_grid()
    origin = (0,0)
    cartesian_grid = {}
    n = "-1"

    corners = [node for node in grid.keys() if len(grid.get(node)) == 2 ]

    print("The four corners to try:", corners)

    four_rotations = []

    for corner in corners:
        n = corner
        origin = (0,0)
        cartesian_grid = {}

        print("starting calculation for corner:", corner)

        grid.clear()
        grid = build_grid()



        while len(grid.keys()) > 1:
            cartesian_grid = cartesian_grid | get_outer_cell_coordinates(grid, origin, n)
        
            neighbours = (cartesian_grid.get(add_vector(origin, (0,1))), cartesian_grid.get(add_vector(origin, (1,0))), cartesian_grid.get(add_vector(origin, (0,0))))
        
            #print(neighbours)
        
            new_corner = (grid.get(neighbours[0]) & grid.get(neighbours[1]))
            new_corner.remove(neighbours[2])
        
            n = next(iter(new_corner))
            #print("n:", n)
        
            #print("New corner at origin", new_corner)
        
            #print("Pruning off the first layer")
        
            prune_cells = get_cells_to_peel(grid)
            for cell in prune_cells:
                remove_cell_from_grid(grid, cell)
        
            origin = add_vector(origin, (1,1))
        
            #cartesian_grid = cartesian_grid | get_outer_cell_coordinates(grid, origin, n)
        
            #print(cartesian_grid)
            if len(grid.keys()) == 1:
                cartesian_grid[origin] = next(iter(grid.keys()))
    
        #print(cartesian_grid)
    

        flipped_grid = flip_grid(cartesian_grid)


        four_rotations.append(cartesian_grid)
        four_rotations.append(flipped_grid)


        print("analysed:", cartesian_grid.get((0,0)), cartesian_grid.get((0,40)),  cartesian_grid.get((40,40)),  cartesian_grid.get((40,0)),"center:" ,flipped_grid.get((20,20)) )
        #print("analysed:", cartesian_grid.get((0,0)), cartesian_grid.get((0,2)),  cartesian_grid.get((2,2)),  cartesian_grid.get((2,0)),"center:" ,flipped_grid.get((20,20)) )
        print("analysed:", flipped_grid.get((0,0)), flipped_grid.get((0,40)),  flipped_grid.get((40,40)),  flipped_grid.get((40,0)), "center:", flipped_grid.get((20,20)))
        #print("analysed:", flipped_grid.get((0,0)), flipped_grid.get((0,2)),  flipped_grid.get((2,2)),  flipped_grid.get((2,0)), "center:", flipped_grid.get((20,20)))

    
    known_cells = [((47,30), "1"), ((29,59), "2"), ((56,35), "3")]
    #known_cells = [((11,20), "1"), ((10,22), "2"), ((12,20), "3")]

    

    for g in four_rotations:
        m_c, v = check_for_correct_orientation(g, known_cells)
        if m_c:
            correct_grid = g
            move_vector = v
            print(v)
        else:
            print(v)



    print("correct grid:")
    print(correct_grid)

    final_grid = move_grid(correct_grid, move_vector)

    print("final grid")
    print(final_grid)

    for point, value in final_grid.items():
        if value == "2026":
            print(value, "at", point)
            break










