import re
import unittest

from faker import Faker

from faker_geoscience.flora.en_US import Provider as EnUsFloraProvider
from faker_geoscience.flora.en_US import data


class EnUsFloraProviderTest(unittest.TestCase):
    """This class contains tests for US provider about flora"""
    def setUp(self):
        self.fake = Faker()
        Faker.seed(0)
        self.fake.add_provider(EnUsFloraProvider)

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
                sum(biome in p[5] for p in data.PLANTS), 3, biome)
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
            plant = self.fake.plant(biome='Great Plains', region='Midwest')
            self.assertIn('Great Plains', plant['biomes'])
            self.assertIn('Midwest', plant['regions'])

    def test_filter_accepts_lists(self):
        for _ in range(30):
            plant = self.fake.plant(biome=['Taiga', 'Tundra'])
            self.assertTrue({'Taiga', 'Tundra'} & set(plant['biomes']))

    def test_filter_is_accent_and_case_insensitive(self):
        for alias in ('eastern temperate forests', 'Eastern_Temperate_Forests',
                      'EASTERN-TEMPERATE-FORESTS'):
            self.assertIn('Eastern Temperate Forests',
                          self.fake.plant(biome=alias)['biomes'])
        self.assertIn('Northeast',
                      self.fake.plant(region='NORTHEAST')['regions'])
        plant = self.fake.plant(biome='marine west coast forest')
        self.assertIn('Marine West Coast Forest', plant['biomes'])

    def test_invalid_filters(self):
        with self.assertRaises(ValueError):
            self.fake.plant_name(biome='Rainforest')
        with self.assertRaises(ValueError):
            self.fake.plant_name(region='Atlantis')

    def test_impossible_combination(self):
        # Tundra has no plants registered for the South region
        with self.assertRaises(ValueError):
            self.fake.plant_name(biome='Tundra', region='South')

    def test_seed_is_reproducible(self):
        Faker.seed(42)
        biome = 'Northern Forests'
        first = [self.fake.plant_name(biome=biome) for _ in range(10)]
        Faker.seed(42)
        second = [self.fake.plant_name(biome=biome) for _ in range(10)]
        self.assertEqual(first, second)

    def test_locale_resolution_by_constructor(self):
        fake = Faker(locale='en_US', providers=['faker_geoscience.flora'])
        self.assertTrue(fake.plant_name(biome='Taiga'))
