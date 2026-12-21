# faker-geoscience
Fake data generators for everything Earth (and beyond!)

`faker-geoscience` is a Community Provider for the Python [faker](https://github.com/joke2k/faker) package, intended to provide generators for data relating to the Earth sciences.

## Install

    pip install faker-geoscience

## Use

Base `faker` does not currently support locale resolution for dynamically linked providers, therefore
locale-specific Provider classes have to be linked explicitly using `Faker.add_provider()`,
or the containing module has to be passed to the Faker constructor (examples below).

    from faker import Faker
    from faker_geoscience import flora
    
    # Example 1: Using Faker.add_provider()
    f = Faker()
    f.add_provider(flora.el_GR.Provider)
    
    # Example 2: Passing to constructor
    f = Faker(locale='el-GR', providers=['flora'])
    
    # Module generators available - may be called
    f.plant_name()

### Brasil (pt_BR)

Flora, geografia e minerais do Brasil. Todos os filtros são opcionais, aceitam
um valor ou uma lista e ignoram acento/maiúscula (`'mata atlantica'`, `'ceara'`).

    from faker import Faker
    from faker_geoscience.flora.pt_BR import Provider as FloraBR
    from faker_geoscience.geography.pt_BR import Provider as GeographyBR
    from faker_geoscience.minerals.pt_BR import Provider as MineralsBR

    f = Faker()
    for provider in (FloraBR, GeographyBR, MineralsBR):
        f.add_provider(provider)

    # Flora: filtros biome e region
    f.plant_name()                                   # 'Pequizeiro'
    f.plant_scientific_name(biome='Caatinga')        # 'Cereus jamacaru'
    f.plant_family(region='Sul')                     # 'Arecaceae'
    f.plant(biome='Cerrado', region='Centro-Oeste')  # dict completo

    # Geografia: filtros region e state (UF ou nome)
    f.mountain_name(state='CE')                      # 'Maciço de Baturité'
    f.mountain(region='Sul')                         # dict com UFs e regiões

    # Minerais: filtros category (gema, minério, industrial), region e state
    f.gemstone_name(state='MG')                      # 'Topázio-imperial'
    f.mineral(category='minério', region='Norte')    # dict com fórmula, Mohs...

Biomas: Amazônia, Caatinga, Cerrado, Mata Atlântica, Pampa, Pantanal.
Regiões: Norte, Nordeste, Centro-Oeste, Sudeste, Sul.

Os dados ficam em `faker_geoscience/<módulo>/pt_BR/data.py`; para adicionar um
registro basta incluir uma linha. Os conjuntos são curados para gerar dados de
teste: valide com a [Flora e Funga do Brasil](https://floradobrasil.jbrj.gov.br),
o IBGE ou o SGB antes de qualquer uso científico.

## Build

    python3 -m build

## Test

    tox

## Contribute

`faker-geoscience` is in early development - we accept any and all relevant contributions! Check out 
[base faker's contributing guidelines](https://github.com/joke2k/faker/blob/master/CONTRIBUTING.rst)
for further information.

## Acknowledgements

Tox/GitHub Actions configuration strongly influenced by [faker-airtravel](https://github.com/dkotschessa/faker_airtravel) and [faker_wifi_essid](https://github.com/SkypLabs/faker-wifi-essid).
