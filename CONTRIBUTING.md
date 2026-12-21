# Contributing a new locale

`faker-geoscience` uses **one locale per country**. A locale is a language plus
a country (`language_COUNTRY`), exactly like Faker's own locales:

| Locale  | Language   | Country        | Status |
|---------|------------|----------------|--------|
| `el_GR` | Greek      | Greece         | names only |
| `pt_BR` | Portuguese | Brazil         | flora, geography, minerals |
| `en_US` | English    | United States  | flora, geography, minerals |

Want `en_AU`, `en_GB`, `en_CA`, `pt_PT`, `es_MX`...? Follow the steps below.
The same language in another country is a **new locale with its own data**:
common names and where a species/mountain/mineral occurs both depend on the
country, so don't try to reuse another country's data files.

## 1. Pick the locale code

Use Faker's naming: lowercase language, underscore, uppercase country
(`en_AU`, not `en-au`). The folder name is the locale code.

## 2. Create the folders

Each module (`flora`, `geography`, `minerals`) gets a folder per locale. Start
with the module you have data for; you don't have to do all three.

```
faker_geoscience/
  _australia.py              # states/regions of your country (see step 3)
  flora/en_AU/
    __init__.py              # the Provider (logic)
    data.py                  # the data (a tuple of tuples)
  geography/en_AU/...
  minerals/en_AU/...
tests/
  test_flora_en_au.py
```

Copy the `en_US` folders as a starting point; they are the reference
implementation.

## 3. Define your country's subdivisions and regions

Create `faker_geoscience/_<country>.py` with a `REGIONS` tuple, a `STATES`
mapping of code -> (name, region) and a `regions_of(states)` helper. See
`_usa.py` (states and Census regions) or `_brazil.py` (UFs and macro-regions).
Use whatever your country officially uses (states, provinces, counties,
nations). Store only the subdivision on each record and **derive the region from
it**, so the data cannot contradict itself.

Flora also needs a list of **biomes** (or ecoregions, bioregions...). Pick the
official classification of your country and say which one in the `data.py`
docstring. A species can belong to several biomes.

## 4. Write `data.py`

One tuple per record. Adding a record is adding one line.

**Flora**: `(common_name, scientific_name, family, order, growth_habit, biomes, regions)`

```python
("Saguaro", "Carnegiea gigantea", "Cactaceae", "Caryophyllales", "cactus",
 (DESERTS,), (WEST,)),
```

**Geography**: `(name, kind, states)`

```python
("Mount Marcy", "peak", ("NY",)),
```

**Minerals**: `(name, formula, crystal_system, mohs_min, mohs_max, category, states)`

```python
("Turquoise", "CuAl6(PO4)4(OH)8·4H2O", "triclinic", 5, 6, GEMSTONE, ("AZ", "NV", "NM")),
```

Rules:

* **Common names are in the locale's language** (`en_AU` -> English, `pt_BR` ->
  Portuguese). Scientific names, families and orders are Latin and follow
  APG IV (conifers: Christenhusz).
* Mineral formulas use plain ASCII digits (`SiO2`, not `SiO₂`); `·` is allowed
  for hydrates.
* Only list places where the thing **naturally occurs**, not where it is
  cultivated or introduced.
* No duplicates (the tests check scientific names / names).
* Long lines are fine in `data.py` (flake8 ignores E501 there).

### Sources and licensing

The project is AGPL-3.0. Only copy facts from sources whose license allows it
(government open data and CC0 / CC BY datasets are typical), do not paste text
from copyrighted books, and **list your sources in the `data.py` docstring**.
Examples: USDA PLANTS and USGS (US), Atlas of Living Australia (AU), Flora e
Funga do Brasil / IBGE / SGB (BR), GBIF and Plants of the World Online (global).
If you are unsure about a record, leave it out.

## 5. Write the Provider

Keep the **same public API in every locale** so users can switch locales
without changing code.

| Module    | Methods | Optional filters |
|-----------|---------|------------------|
| flora     | `plant()`, `plant_name()`, `plant_scientific_name()`, `plant_family()` | `biome`, `region` |
| geography | `mountain()`, `mountain_name()` | `region`, `state` |
| minerals  | `mineral()`, `mineral_name()`, `gemstone_name()` | `category`, `region`, `state` |

Use the shared helpers in `faker_geoscience/_filters.py`:

```python
from ..._filters import build_lookup, resolve

_REGION_LOOKUP = build_lookup(REGIONS)
regions = resolve(region, _REGION_LOOKUP, "region")  # None -> no filter
```

They make filters accept one value or a list, ignore case and accents and
raise a helpful `ValueError` for unknown values. If a combination matches
nothing, raise `ValueError` too. Pick randomly with `self.random_element(...)`
so `Faker.seed()` stays reproducible. The dict returned by `plant()`,
`mountain()` and `mineral()` has the same keys in every locale; the `en_US` and
`pt_BR` providers show them.

## 6. Test it

Copy `tests/test_<module>_en_us.py`, rename it and adapt the values to your
country. The tests check that:

* every record is well formed (scientific names look like `Genus species`,
  families end in `-aceae`, regions/states/biomes are valid, no duplicates);
* each biome and region has enough records;
* filters work for a single value, a list and different spellings;
* invalid values and impossible combinations raise `ValueError`;
* results are reproducible with `Faker.seed()`.

Run everything:

```
pip install faker alphabet-detector flake8
python -m unittest discover -s tests
python -m flake8 faker_geoscience tests
```

(`tox` does the same on several Python versions.) The package supports
Python 3.6+, so avoid newer syntax such as `dataclasses` or the walrus operator.

## 7. Open the pull request

* One locale per pull request, ideally one module per commit.
* Use [Conventional Commits](https://www.conventionalcommits.org/):
  `feat(flora): add en_AU provider`.
* In the description, list your data sources.
* You don't need to edit the README: put a short usage example in the
  Provider's docstring instead.

## Adding records to an existing locale

Just add lines to the locale's `data.py` and run the tests. No other file needs
to change.
