"""
This module simulates the mixing of coffee and milk between two glasses using a spoon.
It demonstrates how quantities equalize over multiple mixing iterations.
"""

from pprint import pprint


def mix_quantities(source: dict, target: dict, spoon_size: float) -> None:
    """
    Mix quantities from the source glass to the target glass using a spoon of given size.

    The amount mixed is proportional to the current quantities in the source glass.
    The total volume in each glass remains constant.

    Args:
        source (dict): Dictionary with 'coffe' and 'milk' keys representing quantities in the source glass.
        target (dict): Dictionary with 'coffe' and 'milk' keys representing quantities in the target glass.
        spoon_size (float): The size of the spoon used for mixing.

    Returns:
        None: Modifies the source and target dictionaries in place.
    """
    total_source = source["coffe"] + source["milk"]
    spoon_coffe_quantity = source["coffe"] * spoon_size / total_source
    spoon_milk_quantity = source["milk"] * spoon_size / total_source
    source["coffe"] -= spoon_coffe_quantity
    source["milk"] -= spoon_milk_quantity
    target["coffe"] += spoon_coffe_quantity
    target["milk"] += spoon_milk_quantity


def main(**kwargs) -> None:
    """
    Main function to simulate the iterative mixing of coffee and milk between two glasses.

    Starts with one glass containing 100 units of milk and another with 100 units of coffee.
    Mixes quantities back and forth for a specified number of iterations, printing the state after each pair of mixes.

    Args:
        **kwargs: Optional keyword arguments.
            spoon_size (float): Size of the spoon for mixing (default: 10.0).
            iterations (int): Number of mixing iterations (default: 50).

    Returns:
        None: Prints the state of the glasses after each iteration.
    """
    milk_glass_quantities = {
        "coffe": 0.0,
        "milk": 100.0,
    }
    coffe_glass_quantities = {
        "coffe": 100.0,
        "milk": 0.0,
    }
    spoon_size = kwargs.get("spoon_size", 10.0)
    iterations = kwargs.get("iterations", 50)
    iteration = 0
    while iteration < iterations:
        mix_quantities(milk_glass_quantities, coffe_glass_quantities, spoon_size)
        mix_quantities(coffe_glass_quantities, milk_glass_quantities, spoon_size)
        print(f"Iteration {iteration + 1}\n- - - - - - - - - -")
        pprint(
            f"Coffe glass: {coffe_glass_quantities} :: Total: {coffe_glass_quantities['coffe'] + coffe_glass_quantities['milk']}"
        )
        pprint(
            f"Milk glass: {milk_glass_quantities} :: Total: {milk_glass_quantities['coffe'] + milk_glass_quantities['milk']}"
        )
        iteration += 1
