from aoc_common import file_dataset_to_string_list
def get_minimum_possible_code(barcode):
    code_ledger = {}
    for c in barcode:
        if (c != "?"):
            if (c in code_ledger):
                code_ledger[c] = code_ledger.get(c) + 1
            else:
                code_ledger[c] = 1
    
    return len(code_ledger)

def split_code(barcode, offset):
    bc = barcode.copy()
    #if (len(bc) % 2 != 0):
    #    bc.append("?")
    sp = 1 + offset
    out = (bc[:sp], bc[sp:])
    diff = len(out[1]) - len(out[0])

    print("out", out, "diff", diff)
    
    for i in range (0,diff):
        out[0].append("?")

    #if out[0][-1] != "?" and out[1][0] != "?":
        #print("New Rule")
    #    out = split_code(barcode, offset + 1)

    return out

def merge_code(code_a, code_b):
    if len(code_a) != len(code_b):
        print("Error, two codes to merge are not the same length:", code_a, code_b)
    
    new_code = []
    for i in range(len(code_a)):
        if code_a[i] == "?":
            new_code.append(code_b[i])
        else:
            new_code.append(code_a[i])
    return new_code


def check_match(code_a, code_b):
    if len(code_a) != len(code_b):
        #print("Error, two codes to compare are not the same length:", code_a, code_b)
        return False
    for i in range(0, len(code_a)):
        if code_a[i] != code_b[i]:
            if code_a[i] != "?" and code_b[i] != "?":
               return False

    return True

def process_barcode(barcode, splitmark):
    min_code_length = get_minimum_possible_code(barcode)
    c1, c2 = split_code(barcode, splitmark)
  
    print("barcode:", barcode, "splitmark:", splitmark, "split 1:", c1, "split 2:", c2)
    
    if check_match(c1, c2):
        print("They match:", c1, c2)
        output_code = merge_code(c1, c2)
        print("Merged code", output_code)
        if (len(c1) == min_code_length):
            print("Can't get any smaller")
            print("input:", barcode, "output:", output_code, "tokens:", len(output_code))
            return (output_code, len(output_code))
        else:
            if (check_match(barcode, output_code)):
                return (output_code, len(output_code))
            return process_barcode(output_code, 0)
    else:
        #if (len(c1) == min_code_length):
        #    print("split don't match but is the min len", barcode, c1, c2)
        #    return (barcode, len(barcode))
          
        #else:
        print("Dont match and not min len, recurse", barcode, c1, c2)
        return process_barcode(barcode, splitmark + 1)


###########################################################################################
# NEW algorithm approach
##########################################################################################

def check_for_unique_positions(barcode, bar_size):
    char_pos_m = {}
    all_unique = True

    for idx in range(0,len(barcode)):
        if barcode[idx] != "?":
            pos = idx % bar_size
            if pos not in char_pos_m:
                char_pos_m[pos] = barcode[idx]
            else:
                if char_pos_m.get(pos) != barcode[idx]:
                    all_unique = False

    return (all_unique, char_pos_m)

def build_solution_code_from_positions(position_m, bar_size):
    code = ["?"] * bar_size
    for pos in position_m.keys():
        code[pos] = position_m.get(pos)

    return code





def process_barcode_new(barcode):
    bar_size = get_minimum_possible_code(barcode)
    unique_positions_found = False

    if bar_size == 0:
        print("Input Code:", barcode, "Solution Code:", ["?"], "token count:", 1)

        return 1

    while not unique_positions_found:
        unique_positions_found, positions_m = check_for_unique_positions(barcode, bar_size)
        bar_size += 1

    solution_code = build_solution_code_from_positions(positions_m, bar_size - 1)

    print("Input Code:", barcode, "Solution Code:", solution_code, "token count:", len(solution_code))


    return len(solution_code)



        

def day_four():
    print("Commencing Day 4")
    barcodes_l = file_dataset_to_string_list("day_four_dataset.txt")

    total_tokens = 0
    
    for barcode in barcodes_l:
        barcode_test = list(barcode)
        tokens = process_barcode_new(barcode)
        total_tokens += tokens
    
    print("Total Tokens is:", total_tokens)



