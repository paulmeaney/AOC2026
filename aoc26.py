import sys;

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
        case _:
            if aoc_day == 0:
                print("You didn't pass in the day as an arg")
            else:
                print("Day ", aoc_day, " is not implemented yet")
            print("Exiting... bye")



if __name__ == "__main__":
    main()
