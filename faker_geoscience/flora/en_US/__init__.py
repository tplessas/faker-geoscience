from .. import Provider as FloraProvider
from ..._filters import build_lookup, resolve
from . import data

_BIOME_LOOKUP = build_lookup(data.BIOMES)
_REGION_LOOKUP = build_lookup(data.REGIONS)


class Provider(FloraProvider):
    """Native US flora: common name, Latin name, family and more.

    Optional filters on every generator: ``biome`` (EPA Level I ecoregion)
    and ``region`` (US Census region). Each accepts one name or a list.

    Biomes:  Northern Forests, Eastern Temperate Forests, Great Plains,
             North American Deserts, Northwestern Forested Mountains,
             Marine West Coast Forest, Mediterranean California, Taiga,
             Tundra, Tropical Wet Forests
    Regions: Northeast, Midwest, South, West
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
                    biome, region))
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
        Return a random native US plant as a dict.
        example: {'common_name': 'Saguaro',
                  'scientific_name': 'Carnegiea gigantea',
                  'genus': 'Carnegiea', 'species': 'gigantea',
                  'family': 'Cactaceae', 'order': 'Caryophyllales',
                  'growth_habit': 'cactus',
                  'biomes': ['North American Deserts'],
                  'regions': ['West']}
        """
        return self._as_dict(self.random_element(self._plants(biome, region)))

    def plant_name(self, biome=None, region=None) -> str:
        """
        Return a random common plant name (en_US).
        example: 'Sugar maple'
        """
        return self.random_element(self._plants(biome, region))[0]

    def plant_scientific_name(self, biome=None, region=None) -> str:
        """
        Return a random plant scientific (Latin) name.
        example: 'Acer saccharum'
        """
        return self.random_element(self._plants(biome, region))[1]

    def plant_family(self, biome=None, region=None) -> str:
        """
        Return the botanical family of a random plant.
        example: 'Sapindaceae'
        """
        return self.random_element(self._plants(biome, region))[2]
