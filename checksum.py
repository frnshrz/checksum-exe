
from __future__ import print_function


def ones_complement(binary_string):
    result = ""

    for bit in binary_string:
        if bit == "0":
            result += "1"
        else:
            result += "0"

    return result


def calculate_checksum(data, word_size):
    total = 0

    
    for i in range(0, len(data), word_size):
        word = data[i:i + word_size]
        total += int(word, 2)

        
        while total >= (1 << word_size):
            carry = total >> word_size
            total = (total & ((1 << word_size) - 1)) + carry

    
    binary_sum = format(total, '0' + str(word_size) + 'b')

  
    return ones_complement(binary_sum)


def verify_checksum(data, check, word_size):
    received_data = data + check
    total = 0

    for i in range(0, len(received_data), word_size):
        word = received_data[i:i + word_size]
        total += int(word, 2)

        while total >= (1 << word_size):
            carry = total >> word_size
            total = (total & ((1 << word_size) - 1)) + carry

    
    return total == (1 << word_size) - 1


def main():
    data = raw_input("Enter binary data: ").strip()
    word_size = int(raw_input("Enter word size: "))

   
    if word_size <= 0:
        print("Word size must be greater than zero.")
        return

    for bit in data:
        if bit != "0" and bit != "1":
            print("Data must contain only 0 and 1.")
            return

   
    remainder = len(data) % word_size
    if remainder != 0:
        padding = word_size - remainder
        data += "0" * padding

    check = calculate_checksum(data, word_size)

    print("Padded data:", data)
    print("Checksum:", check)

    if verify_checksum(data, check, word_size):
        print("Checksum verification: SUCCESS")
    else:
        print("Checksum verification: FAILED")


if __name__ == "__main__":
    main()