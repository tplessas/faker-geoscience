from .. import Provider as MineralsProvider
from ..._filters import build_lookup, resolve
from ..._usa import REGIONS, STATES, regions_of
from . import data

_REGION_LOOKUP = build_lookup(REGIONS)
_STATE_LOOKUP = build_lookup(
    STATES, {code: [name] for code, (name, _) in STATES.items()}
)
_CATEGORY_LOOKUP = build_lookup(data.CATEGORIES)


class Provider(MineralsProvider):
    """US minerals and gemstones.

    Optional filters: ``category`` (gemstone, ore, industrial), ``region``
    (Northeast, Midwest, South, West) and ``state`` (USPS code or full name).
    Each accepts a single value or a list.
    """

    categories = data.CATEGORIES
    regions = REGIONS
    states = tuple(STATES)

    def _minerals(self, category=None, region=None, state=None):
        categories = resolve(category, _CATEGORY_LOOKUP, "category")
        regions = resolve(region, _REGION_LOOKUP, "region")
        states = resolve(state, _STATE_LOOKUP, "state")
        found = [
            m for m in data.MINERALS
            if (categories is None or m[5] in categories)
            and (states is None or states.intersection(m[6]))
            and (regions is None or regions.intersection(regions_of(m[6])))
        ]
        if not found:
            raise ValueError(
                "No minerals found for category={!r}, region={!r} and "
                "state={!r}".format(category, region, state))
        return found

    def mineral(self, category=None, region=None, state=None) -> dict:
        """
        Return a random mineral found in the US as a dict.
        example: {'name': 'Turquoise',
                  'formula': 'CuAl6(PO4)4(OH)8·4H2O',
                  'crystal_system': 'triclinic', 'mohs_min': 5,
                  'mohs_max': 6, 'category': 'gemstone',
                  'states': ['AZ', 'NV', 'NM'], 'regions': ['West']}
        """
        name, formula, system, hmin, hmax, cat, states = self.random_element(
            self._minerals(category, region, state))
        return {
            "name": name, "formula": formula, "crystal_system": system,
            "mohs_min": hmin, "mohs_max": hmax, "category": cat,
            "states": list(states), "regions": regions_of(states),
        }

    def mineral_name(self, category=None, region=None, state=None) -> str:
        """
        Return a random mineral name (en_US).
        example: 'Galena'
        """
        return self.random_element(
            self._minerals(category, region, state))[0]

    def gemstone_name(self, region=None, state=None) -> str:
        """
        Return a random gemstone name (en_US).
        example: 'Peridot'
        """
        return self.mineral_name("gemstone", region, state)
