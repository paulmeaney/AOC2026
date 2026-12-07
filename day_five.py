from aoc_common import file_dataset_to_string_list
import re

def decode_permutation_count(count, number_base):
    num_digits_req = 0
    div = count // number_base
    while div > 0:
        div = div // number_base
        num_digits_req += 1

    output = []        
    r = count
    
    for i in range(num_digits_req, -1, -1):
        q, r = divmod(r, number_base**i)
        output.append(str(q))

    return output

def opcode_decoder(opcode, operand):
    apnd        = re.search(r'\[(\d*)\]', opcode)
    mult        = re.search(r'\[\*(\d*)\]', opcode)
    div         = re.search(r'\[\/(\d*)\]', opcode)
    replace     = re.search(r'\[(\d*)->(\d*)\]', opcode)
    octal       = re.search(r'\[oct\]', opcode)
    backspace   = re.search(r'\[bksp\]', opcode)
     
 
    if apnd:
        return int(str(operand) + apnd.group(1))
    if mult:
        return operand * int(mult.group(1))
    if div:
        return operand // int(div.group(1))
    if replace:
        return int(str(operand).replace(replace.group(1), replace.group(2), -1))
    if octal:
        return int(format(operand, "o"))
    if backspace:
        if operand > 9:
            op_l = list(str(operand))
            op_l = op_l[:-1]
            return int("".join(op_l))
        else:
            return 0
    else:
        print("Error: the opcode could not be decoded")


def day_five():

    input_operations = file_dataset_to_string_list("day_five_dataset.txt")[0].split()
    print(input_operations)

    num_of_operations = len(input_operations)

    set_of_values = set()
    

    for i in range(0, num_of_operations**3):
        op_sel = decode_permutation_count(i, num_of_operations)
        for j in range(0, 3-len(op_sel)):
            op_sel.insert(0,"0")
        operations = []
        for k in op_sel:
            operations.append(input_operations[int(k)])
        

        output = 0
        for op in operations:
            output = opcode_decoder(op, output)


        set_of_values.add(output)


    f_ans_cnt = 0
    for value in set_of_values:
        f_ans_cnt += value
    print("Final Count:", f_ans_cnt)


    limit = 9999
    
    searching = 1

    full_set = set()
    full_set.add(0)
    search_values_set = set()
    search_values_set.add(0)

    #It's done when for every value in the set, every operation results in an answer already in the set OR greater than the limit

    while searching == 1:
        new_value_found = 0
        new_values = []
        for value in search_values_set :
            for operation in input_operations:
                o = opcode_decoder(operation, value)
                if o in full_set or o > limit:
                    continue
                else:
                    new_values.append(o)
                    new_value_found = 1
        search_values_set.clear()
        for v in new_values:
            full_set.add(v)
            search_values_set.add(v)
        searching = new_value_found



    print("full set count:", len(full_set))
    f_ans_cnt = 0
    for value in full_set:
        f_ans_cnt += value
    print("Final Count:", f_ans_cnt)

    #print("3 button:    ", sorted(set_of_values))
    #print("Interserction", sorted(full_set.intersection(set_of_values)))




     

