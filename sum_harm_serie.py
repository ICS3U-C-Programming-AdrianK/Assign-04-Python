#!/usr/bin/env python3
# created by : Adrian student
# Date : 27th Nov 2026
# This program asks the user for a positive number (n)
# , calculates the sum of the harmonic series from 1 …..1/n
# and then displays the results to the user.


def main():
    # set the while loop for invalid inputs
    while True:

        # Set the sum  and counter
        sum = 0
        counter = 1

        # get the user number
        user_number_str = input("Enter a positive integer :")

        # set up a try catch
        try:
            user_number_int = int(user_number_str)

            # set up a condition for a 0 input
            if not (user_number_int == 0):

                # set up a condition for a negative input
                if user_number_int > 0:
                    # set up the loop for the harmonic series
                    while True:
                        decimal = 1 / counter
                        sum = sum + decimal
                        counter = counter + 1
                        if counter > user_number_int:
                            break
                    break
                else:
                    print(
                        f"{user_number_int} is not a positive integer , Please try again."
                    )
            else:
                print(
                    f"{user_number_int} is not acceptable as a valid input , Please try again."
                )
        except ValueError:
            print(f"{user_number_str} is not an integer , Please try again.")
    # Display the sum to user
    print(
        "The sum of the harmonic series of {} is : {:,.2f}".format(user_number_int, sum)
    )

    # Display the finally statement
    print("Thanks for playing!!")


if __name__ == "__main__":
    main()
