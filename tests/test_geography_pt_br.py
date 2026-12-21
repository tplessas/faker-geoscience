import unittest

from faker import Faker

from faker_geoscience._brazil import REGIONS, STATES, regions_of
from faker_geoscience.geography.pt_BR import Provider as PtBrGeographyProvider
from faker_geoscience.geography.pt_BR import data


class PtBrGeographyProviderTest(unittest.TestCase):
    """This class contains tests for brazilian provider about geography"""
    def setUp(self):
        self.fake = Faker()
        Faker.seed(0)
        self.fake.add_provider(PtBrGeographyProvider)

    def test_dataset_integrity(self):
        names = [m[0] for m in data.MOUNTAINS]
        self.assertEqual(len(names), len(set(names)))
        for name, kind, states in data.MOUNTAINS:
            self.assertTrue(name[0].isupper(), name)
            self.assertTrue(kind)
            self.assertTrue(states and set(states) <= set(STATES), name)
        for region in REGIONS:
            self.assertGreaterEqual(
                sum(region in regions_of(m[2]) for m in data.MOUNTAINS), 5)

    def test_mountain_name_and_dict(self):
        for _ in range(50):
            self.assertTrue(self.fake.mountain_name()[0].isupper())
        mountain = self.fake.mountain()
        self.assertEqual(set(mountain),
                         {'name', 'kind', 'states', 'regions'})

    def test_filter_by_state_and_region(self):
        for _ in range(30):
            self.assertIn('CE', self.fake.mountain(state='CE')['states'])
            self.assertIn('CE', self.fake.mountain(state='ceara')['states'])
            self.assertIn('Sul', self.fake.mountain(region='sul')['regions'])
            mountain = self.fake.mountain(
                region='Nordeste', state=['CE', 'BA'])
            self.assertIn('Nordeste', mountain['regions'])
            self.assertTrue({'CE', 'BA'} & set(mountain['states']))

    def test_invalid_and_impossible_filters(self):
        with self.assertRaises(ValueError):
            self.fake.mountain_name(state='XX')
        with self.assertRaises(ValueError):
            self.fake.mountain_name(region='Atlantis')
        with self.assertRaises(ValueError):
            self.fake.mountain_name(region='Norte', state='SP')

    def test_constructor_resolution(self):
        fake = Faker(locale='pt_BR', providers=['faker_geoscience.geography'])
        self.assertTrue(fake.mountain_name(state='MG'))
