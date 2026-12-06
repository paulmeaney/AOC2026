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
