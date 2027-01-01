"""Functions for printing 3D models. Used by 8_15_printing_models.py."""


def print_models(unprinted_designs, completed_models):
    """Print each design, and move it to the completed list."""
    while unprinted_designs:
        design = unprinted_designs.pop()
        print(f"Printing model: {design}")
        completed_models.append(design)


def show_completed_models(completed_models):
    """Show all the models that were printed."""
    print("\nThese models have been printed:")
    for model in completed_models:
        print(f"- {model}")
