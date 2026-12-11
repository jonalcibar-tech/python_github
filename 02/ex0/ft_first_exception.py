def input_temperature(self: string = "") -> int:


def main() -> None:
    temp = input("Enter temperature data")
    print

if __name__ == __main__:
    main()

"""
ft_first_exception

Directory: ex0/
Files to Submit: ft_first_exception.py
Authorized: int(), print()

Your smart agriculture data pipeline receives temperature readings from field sensors.

Sometimes sensors transmit corrupted data or farmers input invalid values through mo-
bile apps. Your data validation layer must filter out bad data before it corrupts your

agricultural analytics.
Write a simple function input_temperature(temp_str) that:
• Takes an input string as a parameter
• Converts it to a number
• Returns the temperature as an integer

Then, write a function test_temperature() that will perform the following tests on
input_temperature():
• Use a valid input ("25")
• Use an invalid input ("abc")
• Handle the case when input_temperature() fails; print an error message
• Show that your program keeps running despite the error

7

Garden Guardian Data Engineering for Smart Agriculture

Example:
$> python3 ft_first_exception.py
=== Garden Temperature ===
Input data is '25'
Temperature is now 25°C
Input data is 'abc'
Caught input_temperature error: invalid literal for int() with base 10: 'abc'
All tests completed - program didn't crash!

You can use the base Exception class, or find out which exceptions
can be raised by input_temperature().

It’s up to you to properly adjust the type hints for these two
functions. Consider this information valid for all the exercises
and upcoming projects.
"""