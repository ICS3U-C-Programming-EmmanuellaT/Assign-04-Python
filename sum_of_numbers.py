#!/usr/bin/env python3
# Created By: Emmanuella Taiwo
# created on 2nd december, 2026
# This program list all possible two numbers that add up to 60 
# in a nested loop and with compound boolean expressions 


def main():
    # this function uses a nested loop to find all possible two numbers that add up to 60

    # process
    for first_number in range(0, 61):
        for second_number in range(0, 61):
            if first_number + second_number == 60 and first_number <= second_number:
                print("{0} + {1} = 60".format(first_number, second_number))


if __name__ == "__main__":
    main()
