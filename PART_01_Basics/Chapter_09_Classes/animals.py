"""Classes for animals. Used by 04_Importing_Classes.py."""


class Animal:
    """A simple model of an animal."""

    def __init__(self, name):
        """Store the animal's name."""
        self.name = name

    def speak(self):
        """Print a sound."""
        print(f"{self.name} makes a sound.")


class Cat(Animal):
    """An animal that meows."""

    def speak(self):
        """Print a cat's sound."""
        print(f"{self.name} says meow.")
