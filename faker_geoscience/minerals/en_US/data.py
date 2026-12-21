"""Minerals and gemstones found in the United States (en_US).

Each entry of ``MINERALS`` is
``(name, formula, crystal_system, mohs_min, mohs_max, category, states)``.

* ``category`` is one of ``gemstone``, ``ore`` or ``industrial``.
* ``states`` are USPS codes of notable US occurrences (not exhaustive).

Curated for generating realistic *test data*; confirm against USGS or Mindat
before any scientific use.
"""

GEMSTONE = "gemstone"
ORE = "ore"
INDUSTRIAL = "industrial"

CATEGORIES = (GEMSTONE, ORE, INDUSTRIAL)

MINERALS = (
    # Gemstones
    ("Turquoise", "CuAl6(PO4)4(OH)8·4H2O", "triclinic", 5, 6, GEMSTONE, ("AZ", "NV", "NM")),
    ("Peridot", "(Mg,Fe)2SiO4", "orthorhombic", 6.5, 7, GEMSTONE, ("AZ",)),
    ("Benitoite", "BaTiSi3O9", "hexagonal", 6, 6.5, GEMSTONE, ("CA",)),
    ("Topaz", "Al2SiO4(F,OH)2", "orthorhombic", 8, 8, GEMSTONE, ("UT", "TX")),
    ("Variscite", "AlPO4·2H2O", "orthorhombic", 3.5, 4.5, GEMSTONE, ("UT", "NV")),
    ("Opal", "SiO2·nH2O", "amorphous", 5.5, 6.5, GEMSTONE, ("NV",)),
    ("Emerald", "Be3Al2Si6O18", "hexagonal", 7.5, 8, GEMSTONE, ("NC",)),
    ("Hiddenite", "LiAlSi2O6", "monoclinic", 6.5, 7, GEMSTONE, ("NC",)),
    ("Sapphire", "Al2O3", "trigonal", 9, 9, GEMSTONE, ("MT",)),
    ("Diamond", "C", "cubic", 10, 10, GEMSTONE, ("AR",)),
    ("Nephrite jade", "Ca2(Mg,Fe)5Si8O22(OH)2", "monoclinic", 6, 6.5, GEMSTONE, ("WY",)),
    ("Agate", "SiO2", "trigonal", 6.5, 7, GEMSTONE, ("MN", "MT", "OR", "WY")),
    ("Sunstone", "(Ca,Na)(Al,Si)4O8", "triclinic", 6, 6.5, GEMSTONE, ("OR",)),
    ("Smoky quartz", "SiO2", "trigonal", 7, 7, GEMSTONE, ("CO",)),
    ("Rhodonite", "MnSiO3", "triclinic", 5.5, 6.5, GEMSTONE, ("MA",)),
    ("Fluorite", "CaF2", "cubic", 4, 4, GEMSTONE, ("IL", "KY")),
    ("Amazonite", "KAlSi3O8", "triclinic", 6, 6.5, GEMSTONE, ("CO",)),
    ("Garnet", "Fe3Al2(SiO4)3", "cubic", 7, 7.5, GEMSTONE, ("NY", "ID")),
    # Ores
    ("Gold", "Au", "cubic", 2.5, 3, ORE, ("CA", "NV", "AK", "SD", "CO")),
    ("Silver", "Ag", "cubic", 2.5, 3, ORE, ("ID", "NV", "CO")),
    ("Native copper", "Cu", "cubic", 2.5, 3, ORE, ("MI", "AZ")),
    ("Galena", "PbS", "cubic", 2.5, 2.5, ORE, ("MO", "WI", "IL")),
    ("Sphalerite", "ZnS", "cubic", 3.5, 4, ORE, ("TN", "MO", "NY")),
    ("Hematite", "Fe2O3", "trigonal", 5, 6.5, ORE, ("MN", "MI")),
    ("Magnetite", "Fe3O4", "cubic", 5.5, 6.5, ORE, ("MN", "NY", "PA")),
    ("Chalcopyrite", "CuFeS2", "tetragonal", 3.5, 4, ORE, ("AZ", "UT", "MT")),
    ("Molybdenite", "MoS2", "hexagonal", 1, 1.5, ORE, ("CO", "ID", "NM")),
    ("Gibbsite", "Al(OH)3", "monoclinic", 2.5, 3.5, ORE, ("AR",)),
    ("Uraninite", "UO2", "cubic", 5, 6, ORE, ("CO", "UT", "NM")),
    ("Pyrite", "FeS2", "cubic", 6, 6.5, ORE, ("CO", "PA", "VA")),
    ("Spodumene", "LiAlSi2O6", "monoclinic", 6.5, 7, ORE, ("NC",)),
    # Industrial minerals
    ("Halite", "NaCl", "cubic", 2.5, 2.5, INDUSTRIAL, ("LA", "TX", "KS", "MI", "NY")),
    ("Gypsum", "CaSO4·2H2O", "monoclinic", 2, 2, INDUSTRIAL, ("TX", "OK", "IA", "NM", "MI")),
    ("Calcite", "CaCO3", "trigonal", 3, 3, INDUSTRIAL, ("IN", "TN", "MO")),
    ("Quartz", "SiO2", "trigonal", 7, 7, INDUSTRIAL, ("AR", "CO")),
    ("Barite", "BaSO4", "orthorhombic", 3, 3.5, INDUSTRIAL, ("NV", "MO")),
    ("Trona", "Na3(CO3)(HCO3)·2H2O", "monoclinic", 2.5, 2.5, INDUSTRIAL, ("WY", "CA")),
    ("Borax", "Na2B4O7·10H2O", "monoclinic", 2, 2.5, INDUSTRIAL, ("CA",)),
    ("Kaolinite", "Al2Si2O5(OH)4", "triclinic", 2, 2.5, INDUSTRIAL, ("GA", "SC")),
    ("Talc", "Mg3Si4O10(OH)2", "monoclinic", 1, 1, INDUSTRIAL, ("VT", "NY", "MT", "TX")),
    ("Graphite", "C", "hexagonal", 1, 2, INDUSTRIAL, ("AL", "NY")),
    ("Wollastonite", "CaSiO3", "triclinic", 4.5, 5, INDUSTRIAL, ("NY",)),
    ("Muscovite", "KAl2(AlSi3O10)(OH)2", "monoclinic", 2, 2.5, INDUSTRIAL, ("NC",)),
    ("Orthoclase", "KAlSi3O8", "monoclinic", 6, 6, INDUSTRIAL, ("NC",)),
)
