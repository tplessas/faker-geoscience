import unittest

from faker import Faker

from faker_geoscience._usa import REGIONS, STATES, regions_of
from faker_geoscience.geography.en_US import Provider as EnUsGeographyProvider
from faker_geoscience.geography.en_US import data


class EnUsGeographyProviderTest(unittest.TestCase):
    """This class contains tests for US provider about geography"""
    def setUp(self):
        self.fake = Faker()
        Faker.seed(0)
        self.fake.add_provider(EnUsGeographyProvider)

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
            self.assertIn('CO', self.fake.mountain(state='CO')['states'])
            self.assertIn('CO', self.fake.mountain(state='colorado')['states'])
            self.assertIn('South',
                          self.fake.mountain(region='south')['regions'])
            mountain = self.fake.mountain(
                region='West', state=['CO', 'WA'])
            self.assertIn('West', mountain['regions'])
            self.assertTrue({'CO', 'WA'} & set(mountain['states']))

    def test_invalid_and_impossible_filters(self):
        with self.assertRaises(ValueError):
            self.fake.mountain_name(state='XX')
        with self.assertRaises(ValueError):
            self.fake.mountain_name(region='Atlantis')
        with self.assertRaises(ValueError):
            self.fake.mountain_name(region='Northeast', state='CA')

    def test_constructor_resolution(self):
        fake = Faker(locale='en_US', providers=['faker_geoscience.geography'])
        self.assertTrue(fake.mountain_name(state='NY'))
