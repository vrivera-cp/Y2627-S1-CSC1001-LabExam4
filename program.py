import sys

from data import Bird

def read_bird(line: str) -> Bird:
    data = line.split()

    species = data[0]

    sightings = data[1]

    return Bird(species, sightings)

if __name__ == "__main__":
    birds = []

    with open(sys.argv[1], "r") as f:
        for line in f:
            bird = read_bird(line)
            birds.append(bird)

    for bird in birds:
        print(bird)
