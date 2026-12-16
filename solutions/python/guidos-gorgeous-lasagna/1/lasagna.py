"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2


def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """

    result = EXPECTED_BAKE_TIME - elapsed_bake_time
    return result


def preparation_time_in_minutes(number_of_layers):
    """
    Calculate how long it takes to prepare a layer of lasagna

    Parameters:
        number_of_layers(int): how many layers you want to add to the lasagna.
    
    Returns:
        int: how long it'll take to make a layer. 

    Function that takes the number of layers as a parameter and multiplies it by 2, returning the product as the preparation time.
    """

    return 2 * number_of_layers



#TODO (student): define the 'elapsed_time_in_minutes()' function below.
def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """
    Calculate the total time spent in the kitchen

    Parameters:
        number_of_layers(int): how many layers you want to add to the lasagna.
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: the total time spent cooking.

    Function that takes the number of layers and the time spent in baking already, adds them together and gives you the total time spent in the kitchen.
    """


    result = (number_of_layers * 2) + elapsed_bake_time

    return result


