import re
import unittest

from faker import Faker

from faker_geoscience.flora.pt_BR import Provider as PtBrFloraProvider
from faker_geoscience.flora.pt_BR import data


class PtBrFloraProviderTest(unittest.TestCase):
    """This class contains tests for brazilian provider about flora"""
    def setUp(self):
        self.fake = Faker()
        Faker.seed(0)
        self.fake.add_provider(PtBrFloraProvider)

    def test_dataset_integrity(self):
        """
        - scientific names look like 'Genus epithet'
        - families end with 'aceae' and orders with 'ales'
        - biomes and regions are valid
        - no duplicated scientific names
        """
        names = [p[1] for p in data.PLANTS]
        self.assertEqual(len(names), len(set(names)))
        for common, sci, family, order, habit, biomes, regions in data.PLANTS:
            self.assertTrue(common)
            self.assertTrue(re.match(r'^[A-Z][a-z]+ [a-z-]+$', sci), sci)
            self.assertTrue(family.endswith('aceae'), family)
            self.assertTrue(order.endswith('ales'), order)
            self.assertTrue(habit)
            self.assertTrue(biomes and set(biomes) <= set(data.BIOMES), sci)
            self.assertTrue(regions and set(regions) <= set(data.REGIONS), sci)

    def test_every_biome_and_region_has_enough_plants(self):
        for biome in data.BIOMES:
            self.assertGreaterEqual(
                sum(biome in p[5] for p in data.PLANTS), 8, biome)
        for region in data.REGIONS:
            self.assertGreaterEqual(
                sum(region in p[6] for p in data.PLANTS), 8, region)

    def test_plant_generators_without_filters(self):
        for _ in range(100):
            self.assertTrue(self.fake.plant_name()[0].isupper())
            self.assertTrue(re.match(
                r'^[A-Z][a-z]+ [a-z-]+$', self.fake.plant_scientific_name()))
            self.assertTrue(self.fake.plant_family().endswith('aceae'))

    def test_plant_dict(self):
        plant = self.fake.plant()
        self.assertEqual(
            set(plant),
            {'common_name', 'scientific_name', 'genus', 'species', 'family',
             'order', 'growth_habit', 'biomes', 'regions'})
        self.assertEqual(
            plant['scientific_name'],
            plant['genus'] + ' ' + plant['species'])

    def test_filter_by_biome(self):
        for biome in data.BIOMES:
            for _ in range(30):
                self.assertIn(biome, self.fake.plant(biome=biome)['biomes'])

    def test_filter_by_region(self):
        for region in data.REGIONS:
            for _ in range(30):
                plant = self.fake.plant(region=region)
                self.assertIn(region, plant['regions'])

    def test_filter_by_biome_and_region(self):
        for _ in range(30):
            plant = self.fake.plant(biome='Caatinga', region='Nordeste')
            self.assertIn('Caatinga', plant['biomes'])
            self.assertIn('Nordeste', plant['regions'])

    def test_filter_accepts_lists(self):
        for _ in range(30):
            plant = self.fake.plant(biome=['Pampa', 'Pantanal'])
            self.assertTrue({'Pampa', 'Pantanal'} & set(plant['biomes']))

    def test_filter_is_accent_and_case_insensitive(self):
        for alias in ('mata atlantica', 'Mata_Atlantica', 'MATA-ATLÂNTICA'):
            self.assertIn('Mata Atlântica',
                          self.fake.plant(biome=alias)['biomes'])
        self.assertIn('Centro-Oeste',
                      self.fake.plant(region='centro oeste')['regions'])
        self.assertIn('Amazônia', self.fake.plant(biome='amazonia')['biomes'])

    def test_invalid_filters(self):
        with self.assertRaises(ValueError):
            self.fake.plant_name(biome='Tundra')
        with self.assertRaises(ValueError):
            self.fake.plant_name(region='Atlantis')

    def test_impossible_combination(self):
        # Pampa has no plants registered for the Norte region
        with self.assertRaises(ValueError):
            self.fake.plant_name(biome='Pampa', region='Norte')

    def test_seed_is_reproducible(self):
        Faker.seed(42)
        first = [self.fake.plant_name(biome='Cerrado') for _ in range(10)]
        Faker.seed(42)
        second = [self.fake.plant_name(biome='Cerrado') for _ in range(10)]
        self.assertEqual(first, second)

    def test_locale_resolution_by_constructor(self):
        fake = Faker(locale='pt_BR', providers=['faker_geoscience.flora'])
        self.assertTrue(fake.plant_name(biome='Caatinga'))
