import sys;

def aoc_print(msg):
    if dbg:
        print(msg)

def file_dataset_to_string_list(filename):
        with open(filename) as f:
            filedata_s = f.read().splitlines()
        return filedata_s

def convert_string_list_to_integer_list(string_list):
    data_i = []
    for data_s in string_list:
        data_i.append(int(data_s))
    return data_i

def get_dict_of_data_occurences(dataset_list):
    dataset_occ = {}
    for data in dataset_list:
        if (data in dataset_occ):
            dataset_occ[data] = dataset_occ.get(data) + 1
        else:
            dataset_occ[data] = 1

    return dataset_occ


def day_one():
    file = "day_one_dataset.txt"
    data_s = file_dataset_to_string_list(file)
    data_i = convert_string_list_to_integer_list(data_s)
    data_o = get_dict_of_data_occurences(data_i)
    print("sorting the data...")
    sorted_data_l = sorted(data_o.items(), key=lambda kv: kv[1], reverse=True)
    last_idx = len(sorted_data_l) - 1
    top_three_data_o = sorted_data_l[:3]
    bottom_three_data_o = sorted_data_l[last_idx-2:]
    print("multiplying the top three together...")
    top_three_mult = 0
    for i in range (0,3):
        if i == 0:
            top_three_mult = top_three_data_o[i][0]
        else:
            top_three_mult = top_three_mult * top_three_data_o[i][0]

    print("Answer is ", top_three_mult)


    print("Bottom Three ", bottom_three_data_o)
    print("multiplying the bottom three together...")
    bottom_three_mult = 0
    for i in range (0,3):
        if i == 0:
            bottom_three_mult = bottom_three_data_o[i][0]
        else:
            bottom_three_mult = bottom_three_mult * bottom_three_data_o[i][0]

    print("Answer is ", bottom_three_mult)


def encode_day_two_colors(color_code):
    encoded_color = 0
    match color_code:
        case "r":
            encoded_color = 1
        case "o":
            encoded_color = 2
        case "y":
            encoded_color = 3
        case "g":
            encoded_color = 4
        case "b":
            encoded_color = 5
        case "v":
            encoded_color = 6
        case _:
            print("Unknown color code in sequence! code: ", color_code)
    return encoded_color


def count_next_hop_day_two(current_color, next_color):
    curr_c = encode_day_two_colors(current_color)
    next_c = encode_day_two_colors(next_color)

    hop_count_x = next_c - curr_c
    if (hop_count_x == 0):
        hop_count = 6
    elif (hop_count_x < 0):
        hop_count = hop_count_x + 6
    else:
        hop_count = hop_count_x

    return hop_count


def day_two_sort_dataset_for_max_hops(dataset_s):
    dataset_l = list(dataset_s)
    return sorted(dataset_l, key=sorting_keys_for_day_two_dataset, reverse=True)
    

def sorting_keys_for_day_two_dataset(color):
    if color == "r":
        return 7
    return encode_day_two_colors(color)


def day_two():
    print("Read File for day two")
    dataset = file_dataset_to_string_list("day_two_dataset.txt")[0]
    
    accu_hops = 0
    current_color = "r"
    for color in dataset:
        accu_hops = accu_hops + count_next_hop_day_two(current_color, color)
        current_color = color


    print("accumalated hops is: ", accu_hops)

    print("Part 2, maximum hops")
    dataset_m = day_two_sort_dataset_for_max_hops(dataset)

    accu_hops = 0
    current_color = "r"
    for color in dataset_m:
        accu_hops = accu_hops + count_next_hop_day_two(current_color, color)
        current_color = color

    print("Longest hop answer: ", accu_hops)


def build_set_of_coordinates(match_marker, dataset):
    c_set = set()
    for y in range(0,len(dataset)):
        for x in range(0,len(dataset[y])):
            if (dataset[y][x] == match_marker):
                c_set.add((x,y))


    return c_set

def d3_find_next_point(point, sorted_dataset, x_boundary):
    #Search along the x axis. Y is static and x ++
    limit = x_boundary + 1
    start = point[0] + 1
    y = point[1]

    for x in range(start, limit):
        if (x, y) in sorted_dataset:
            return (x,y)

    return (-1,-1)


def d3_2_find_all_points(point, sorted_dataset, x_boundary, y_boundary):
    x_lim = x_boundary + 1
    y_lim = y_boundary + 1
     
    x_start = point[0] + 1
    y_start = point[1] + 1

    points = []

    for y in range (y_start, y_lim):
        for x in range (x_start, x_lim): ##sweep
            if (x,y) in sorted_dataset:
                points.append((x,y))

    return points


def d3_calculate_corner_points_of_square(a, b):
    x_dist = b[0] - a[0]
    transform_v = ((0,0), (0,x_dist), (x_dist,0), (x_dist,x_dist))
    corners = set()
    for v in transform_v:
        corners.add((a[0]+v[0], a[1]+v[1]))

    #print("Corners For point ", a, " and ", b, " are ", corners)

    return corners

def d_calculate_corner_points_rotated_square(a, b):
    x_dist =  b[0] - a[0]  #3
    y_dist =  b[1] - a[1]  #1

    transform_v = ((0,0), (x_dist, y_dist), (-y_dist, x_dist), (-x_dist, -y_dist))

    corners = []
    corners.append((a[0]+transform_v[0][0], a[1]+transform_v[0][1]))
    for i in range(1,4):
        c = (corners[-1][0] + transform_v[i][0], corners[-1][1]+transform_v[i][1])
        corners.append(c)

    return corners

def d3_match_shape(points, dataset):
    for point in points:
        if point not in dataset:
            return False
    return True

def day_three():
    print("Day three start. Building the set of tree co-ordinates...")
    dataset_r = file_dataset_to_string_list("day_three_dataset.txt")
    h = 0
    c = 0
    for line in dataset_r:
        for char in line:
            c +=1
            if char == "#":
                h += 1

    print("total chars is", c)
    print("total trees is", h)

    tree_coordinates = build_set_of_coordinates("#", dataset_r)
    sorted_dataset = sorted(tree_coordinates, key=lambda point: (point[1], point[0]))
    treecount = len(sorted_dataset)



    #boundary = sorted_dataset[-1][0]
    #********************************
    # this calculation of boundary introduced a sneaky bug.
    # The intet was to find the X axis boundary (the largest index on the cooridinate's x)
    # Lazily selected sorted_dataset[-1][0] which was the last tree's corrdinate's x
    # What this did was select the x coordinate of the tree in the last row (y)
    # Any data set with a tree in the last row last column would pass correctly
    # The test set did not have a tree here, so it would cut out a portion of the forest's trees
    # The fix is to use len(dataset_r[0]) this will get the max x value of the first row
    boundary = len(dataset_r[0])
    count = 0

    print("boundary:", boundary)

    for tree in sorted_dataset:
        tree_n = d3_find_next_point(tree, sorted_dataset, boundary)
        while tree_n != (-1,-1):
            tree_points = d3_calculate_corner_points_of_square(tree, tree_n)
            if d3_match_shape(tree_points, sorted_dataset):
                count += 1
            tree_n = d3_find_next_point(tree_n, sorted_dataset, boundary)

    print("Square count is ", count)

    boundary_x = len(dataset_r[0])
    boundary_y = len(dataset_r)

    print("Boundary X:", boundary_x, "Boundary y:", boundary_y)

    count_diag = 0
    for tree in sorted_dataset: # Its sorted by row so we only need to search space where x and y are larger
        point_a = (tree[0], tree[1])


        all_possible_next_point = d3_2_find_all_points(point_a, sorted_dataset, boundary_x, boundary_y)
        for point_b in all_possible_next_point:
            test_points = d_calculate_corner_points_rotated_square(point_a, point_b)
            if d3_match_shape(test_points, sorted_dataset):
                count_diag += 1
            
    print("diagonal count is:", count_diag)
    

def main():
    print("Welcome to Advent of Code 2026")
    if len(sys.argv) > 1:
        print("Today its day: ", sys.argv[1])
        aoc_day = int(sys.argv[1])
    else:
        print("No Day specified")
        aoc_day = 0


    match aoc_day:
        case 1:
            print("Commencing Day 1")
            day_one()

        case 2:
            print("Commencing Day 2")
            day_two()
        case 3:
            print("Commencing Day 3")
            day_three()
        case _:
            if aoc_day == 0:
                print("You didn't pass in the day as an arg")
            else:
                print("Day ", aoc_day, " is not implemented yet")
            print("Exiting... bye")



if __name__ == "__main__":
    main()
