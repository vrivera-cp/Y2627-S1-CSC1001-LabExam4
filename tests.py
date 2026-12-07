import unittest

from data import Bird
from program import read_bird

class BirdTests(unittest.TestCase):
    def test_species(self) -> None:
        line = "turkey vulture,5"

        result = read_bird(line)

        self.assertEqual("turkey vulture", result.species)

    def test_sightings(self) -> None:
        line = "turkey vulture,5"

        result = read_bird(line)

        self.assertEqual(5, result.sightings)

    def test_whitespace(self) -> None:
        line = "    turkey vulture,5\n"

        result = read_bird(line)

        self.assertEqual(Bird("turkey vulture", 5), result)

if __name__ == "__main__":
    unittest.main()
