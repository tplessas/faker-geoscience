from .. import Provider as GeographyProvider
from ..._brazil import REGIONS, STATES, regions_of
from ..._filters import build_lookup, resolve
from . import data

_REGION_LOOKUP = build_lookup(REGIONS)
_STATE_LOOKUP = build_lookup(
    STATES, {uf: [name] for uf, (name, _) in STATES.items()}
)


class Provider(GeographyProvider):
    """Brazilian geography. Filters ``region`` and ``state`` are optional.

    ``state`` accepts a UF code or full name ('CE', 'Ceará'); ``region`` one
    of Norte, Nordeste, Centro-Oeste, Sudeste, Sul. Both accept a single value
    or a list.
    """

    regions = REGIONS
    states = tuple(STATES)

    def _mountains(self, region=None, state=None):
        regions = resolve(region, _REGION_LOOKUP, "region")
        states = resolve(state, _STATE_LOOKUP, "state")
        found = [
            m for m in data.MOUNTAINS
            if (states is None or states.intersection(m[2]))
            and (regions is None or regions.intersection(regions_of(m[2])))
        ]
        if not found:
            raise ValueError(
                "No mountains found for region={!r} and state={!r}".format(
                    region, state))
        return found

    def mountain(self, region=None, state=None) -> dict:
        """
        Return a random Brazilian mountain/range as a dict.
        example: {'name': 'Maciço de Baturité', 'kind': 'maciço',
                  'states': ['CE'], 'regions': ['Nordeste']}
        """
        name, kind, states = self.random_element(
            self._mountains(region, state))
        return {"name": name, "kind": kind, "states": list(states),
                "regions": regions_of(states)}

    def mountain_name(self, region=None, state=None) -> str:
        """
        Return a random Brazilian mountain name.
        example: 'Pico da Bandeira'
        """
        return self.random_element(self._mountains(region, state))[0]
