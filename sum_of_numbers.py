#!/usr/bin/env python3
# Created By: Emmanuella Taiwo
# created on 2nd december, 2026
# This program list all possible two numbers that add up to 60


def main():
    # Print every possible two numbers that add up to 60.
    for first_number in range(61):
        second_number = 60 - first_number
        print("The two numbers are {} and {}".format(first_number, second_number))


if __name__ == "__main__":
    main()
