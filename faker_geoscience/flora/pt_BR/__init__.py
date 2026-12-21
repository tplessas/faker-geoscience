from .. import Provider as FloraProvider
from ..._filters import build_lookup, resolve
from . import data

_BIOME_LOOKUP = build_lookup(data.BIOMES)
_REGION_LOOKUP = build_lookup(data.REGIONS)


class Provider(FloraProvider):
    """Native Brazilian flora: popular name, Latin name, family and more.

    Every generator accepts two optional filters, ``biome`` and ``region``
    (a single name or a list of names). When both are given, only plants that
    occur in the biome(s) *and* the region(s) are considered.

    Biomes:  Amazônia, Caatinga, Cerrado, Mata Atlântica, Pampa, Pantanal
    Regions: Norte, Nordeste, Centro-Oeste, Sudeste, Sul
    """

    biomes = data.BIOMES
    regions = data.REGIONS

    def _plants(self, biome=None, region=None):
        biomes = resolve(biome, _BIOME_LOOKUP, "biome")
        regions = resolve(region, _REGION_LOOKUP, "region")
        plants = [
            p for p in data.PLANTS
            if (biomes is None or biomes.intersection(p[5]))
            and (regions is None or regions.intersection(p[6]))
        ]
        if not plants:
            raise ValueError(
                "No plants found for biome={!r} and region={!r}".format(
                    biome, region
                )
            )
        return plants

    @staticmethod
    def _as_dict(plant):
        common, scientific, family, order, habit, biomes, regions = plant
        genus, epithet = scientific.split(" ", 1)
        return {
            "common_name": common,
            "scientific_name": scientific,
            "genus": genus,
            "species": epithet,
            "family": family,
            "order": order,
            "growth_habit": habit,
            "biomes": list(biomes),
            "regions": list(regions),
        }

    def plant(self, biome=None, region=None) -> dict:
        """
        Return a random native Brazilian plant as a dict.
        example: {'common_name': 'Mandacaru',
                  'scientific_name': 'Cereus jamacaru',
                  'genus': 'Cereus', 'species': 'jamacaru',
                  'family': 'Cactaceae', 'order': 'Caryophyllales',
                  'growth_habit': 'cacto', 'biomes': ['Caatinga'],
                  'regions': ['Nordeste', 'Sudeste']}
        """
        return self._as_dict(self.random_element(self._plants(biome, region)))

    def plant_name(self, biome=None, region=None) -> str:
        """
        Return a random popular plant name (pt_BR).
        example: 'Mandacaru'
        """
        return self.random_element(self._plants(biome, region))[0]

    def plant_scientific_name(self, biome=None, region=None) -> str:
        """
        Return a random plant scientific (Latin) name.
        example: 'Cereus jamacaru'
        """
        return self.random_element(self._plants(biome, region))[1]

    def plant_family(self, biome=None, region=None) -> str:
        """
        Return the botanical family of a random plant.
        example: 'Cactaceae'
        """
        return self.random_element(self._plants(biome, region))[2]
