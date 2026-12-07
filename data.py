class Bird:
    def __init__(self, species:str, sightings: int):
        self.species = species
        self.sightings = sightings

    def __str__(self) -> str:
        return f'{self.species} ({self.sightings})'

    def __repr__(self) -> str:
        return f'Bird(species="{self.species}", sightings={self.sightings})'

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, Bird)
            and self.species == other.species
            and self.sightings == other.sightings
        )
