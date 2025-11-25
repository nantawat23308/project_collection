import sys
import argparse

true_state = [1, 2, 4, 8, 10, 20, 40, 80, 0]

parser = argparse.ArgumentParser(description='For check Sensor by Hex from sensor read data please sort position by fan numbers')
parser.add_argument('integers', metavar='N', type=int, nargs='+',
                    help='an integer for the accumulator')


def comp_hex_to_bits(post, hex_value1, hex_value2):
    bin_val_com = []
    decimal = int(hex_value1, 16)
    decimal_2 = int(hex_value2, 16)
    compare = decimal ^ decimal_2
    binary_string = bin(compare)[2:]
    binary_string = binary_string.zfill(max(len(hex_value1), len(hex_value2)) * 4)
    for i, bit in enumerate(binary_string):
        if bit == '1':
            if post == 9:
                post = "LOW"
            bin_val_com.append(8-i)
    if bin_val_com:
        print("Test Fan Sensor {}".format(post))
        print("Differing position at FAN sensor {}".format(bin_val_com))
    return binary_string



if __name__ == "__main__":
    print(sys.argv[1:10])
    str_true_state = [str(i) for i in true_state]
    print(str_true_state)
    list_check = list(zip(str_true_state, sys.argv[1:]))
    # print(list_check)
    for i, ind in enumerate(list_check):
        comp_hex_to_bits(i+1, ind[0], ind[1])
