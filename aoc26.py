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
        case _:
            if aoc_day == 0:
                print("You didn't pass in the day as an arg")
            else:
                print("Day ", aoc_day, " is not implemented yet")
            print("Exiting... bye")



if __name__ == "__main__":
    main()
