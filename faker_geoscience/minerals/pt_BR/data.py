"""Minerals and gemstones found in Brazil (pt_BR).

Each entry of ``MINERALS`` is
``(name, formula, crystal_system, mohs_min, mohs_max, category, states)``.

* ``category`` is one of ``gema``, ``minério`` or ``industrial``.
* ``states`` are UF codes of notable Brazilian occurrences (not exhaustive).

Curated for generating realistic *test data*; confirm against the Serviço
Geológico do Brasil (SGB/CPRM) or Mindat before any scientific use.
"""

GEMA = "gema"
MINERIO = "minério"
INDUSTRIAL = "industrial"

CATEGORIES = (GEMA, MINERIO, INDUSTRIAL)

MINERALS = (
    # Gemas
    ("Ametista", "SiO2", "trigonal", 7, 7, GEMA, ("RS", "BA", "MG")),
    ("Citrino", "SiO2", "trigonal", 7, 7, GEMA, ("RS", "MG")),
    ("Ágata", "SiO2", "trigonal", 6.5, 7, GEMA, ("RS",)),
    ("Quartzo-rosa", "SiO2", "trigonal", 7, 7, GEMA, ("MG",)),
    ("Cristal-de-rocha", "SiO2", "trigonal", 7, 7, GEMA, ("MG", "GO", "BA", "TO")),
    ("Topázio-imperial", "Al2SiO4(F,OH)2", "ortorrômbico", 8, 8, GEMA, ("MG",)),
    ("Água-marinha", "Be3Al2Si6O18", "hexagonal", 7.5, 8, GEMA, ("MG", "BA")),
    ("Esmeralda", "Be3Al2Si6O18", "hexagonal", 7.5, 8, GEMA, ("BA", "GO", "MG")),
    ("Turmalina", "Na(Li,Al)3Al6(BO3)3Si6O18(OH)4", "trigonal", 7, 7.5, GEMA, ("MG", "PB", "RN")),
    ("Diamante", "C", "cúbico", 10, 10, GEMA, ("MG", "BA", "MT")),
    ("Alexandrita", "BeAl2O4", "ortorrômbico", 8.5, 8.5, GEMA, ("BA", "MG")),
    ("Opala", "SiO2·nH2O", "amorfo", 5.5, 6.5, GEMA, ("PI", "BA")),
    ("Safira", "Al2O3", "trigonal", 9, 9, GEMA, ("BA", "MG")),
    ("Granada", "Fe3Al2(SiO4)3", "cúbico", 7, 7.5, GEMA, ("MG", "BA")),
    ("Kunzita", "LiAlSi2O6", "monoclínico", 6.5, 7, GEMA, ("MG",)),
    # Minérios
    ("Hematita", "Fe2O3", "trigonal", 5, 6.5, MINERIO, ("MG", "PA")),
    ("Magnetita", "Fe3O4", "cúbico", 5.5, 6.5, MINERIO, ("MG", "PA", "GO")),
    ("Ouro", "Au", "cúbico", 2.5, 3, MINERIO, ("PA", "MT", "MG", "GO", "AM")),
    ("Cassiterita", "SnO2", "tetragonal", 6, 7, MINERIO, ("RO", "AM", "MG")),
    ("Gibbsita", "Al(OH)3", "monoclínico", 2.5, 3.5, MINERIO, ("PA", "MG")),
    ("Pirolusita", "MnO2", "tetragonal", 6, 6.5, MINERIO, ("MG", "PA", "MT")),
    ("Pirocloro", "(Na,Ca)2Nb2O6(OH,F)", "cúbico", 5, 5.5, MINERIO, ("GO", "MG")),
    ("Columbita-tantalita", "(Fe,Mn)(Nb,Ta)2O6", "ortorrômbico", 6, 6, MINERIO, ("MG", "RN", "PB")),
    ("Calcopirita", "CuFeS2", "tetragonal", 3.5, 4, MINERIO, ("PA", "BA", "GO")),
    ("Cromita", "FeCr2O4", "cúbico", 5.5, 5.5, MINERIO, ("BA",)),
    ("Ilmenita", "FeTiO3", "trigonal", 5, 5.5, MINERIO, ("BA", "ES", "RJ")),
    ("Zirconita", "ZrSiO4", "tetragonal", 7.5, 7.5, MINERIO, ("RJ", "BA")),
    ("Monazita", "(Ce,La,Nd,Th)PO4", "monoclínico", 5, 5.5, MINERIO, ("ES", "BA", "RJ")),
    ("Esfalerita", "ZnS", "cúbico", 3.5, 4, MINERIO, ("MG",)),
    ("Galena", "PbS", "cúbico", 2.5, 2.5, MINERIO, ("BA", "PR")),
    # Minerais industriais
    ("Quartzo", "SiO2", "trigonal", 7, 7, INDUSTRIAL, ("MG", "GO", "BA", "RS")),
    ("Fluorita", "CaF2", "cúbico", 4, 4, INDUSTRIAL, ("SC", "PR")),
    ("Calcita", "CaCO3", "trigonal", 3, 3, INDUSTRIAL, ("MG", "SP", "PR")),
    ("Apatita", "Ca5(PO4)3(F,Cl,OH)", "hexagonal", 5, 5, INDUSTRIAL, ("GO", "MG", "SP")),
    ("Gipsita", "CaSO4·2H2O", "monoclínico", 2, 2, INDUSTRIAL, ("PE", "CE", "PI")),
    ("Halita", "NaCl", "cúbico", 2.5, 2.5, INDUSTRIAL, ("AL", "SE")),
    ("Grafita", "C", "hexagonal", 1, 2, INDUSTRIAL, ("MG", "BA", "CE")),
    ("Talco", "Mg3Si4O10(OH)2", "monoclínico", 1, 1, INDUSTRIAL, ("MG", "PR", "BA")),
    ("Caulinita", "Al2Si2O5(OH)4", "triclínico", 2, 2.5, INDUSTRIAL, ("PA", "AP")),
    ("Barita", "BaSO4", "ortorrômbico", 3, 3.5, INDUSTRIAL, ("BA",)),
)
