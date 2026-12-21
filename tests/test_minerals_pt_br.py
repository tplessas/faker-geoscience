import re
import unittest

from faker import Faker

from faker_geoscience._brazil import STATES
from faker_geoscience.minerals.pt_BR import Provider as PtBrMineralsProvider
from faker_geoscience.minerals.pt_BR import data


class PtBrMineralsProviderTest(unittest.TestCase):
    """This class contains tests for brazilian provider about minerals"""
    def setUp(self):
        self.fake = Faker()
        Faker.seed(0)
        self.fake.add_provider(PtBrMineralsProvider)

    def test_dataset_integrity(self):
        names = [m[0] for m in data.MINERALS]
        self.assertEqual(len(names), len(set(names)))
        for name, formula, system, hmin, hmax, cat, states in data.MINERALS:
            self.assertTrue(name[0].isupper(), name)
            self.assertTrue(re.match(r'^[A-Za-z0-9(),·.\-]+$', formula), name)
            self.assertTrue(system)
            self.assertTrue(1 <= hmin <= hmax <= 10, name)
            self.assertIn(cat, data.CATEGORIES)
            self.assertTrue(states and set(states) <= set(STATES), name)

    def test_generators(self):
        for _ in range(50):
            self.assertTrue(self.fake.mineral_name()[0].isupper())
            self.assertEqual(self.fake.mineral()['category'] in
                             data.CATEGORIES, True)
        gems = {m[0] for m in data.MINERALS if m[5] == 'gema'}
        for _ in range(50):
            self.assertIn(self.fake.gemstone_name(), gems)

    def test_filters(self):
        for _ in range(30):
            self.assertEqual(
                self.fake.mineral(category='Minério')['category'], 'minério')
            self.assertIn('MG', self.fake.mineral(state='mg')['states'])
            self.assertIn('Nordeste',
                          self.fake.mineral(region='Nordeste')['regions'])
            gem = self.fake.mineral(category='gema', region='Sul')
            self.assertEqual(gem['category'], 'gema')
            self.assertIn('Sul', gem['regions'])

    def test_invalid_filters(self):
        with self.assertRaises(ValueError):
            self.fake.mineral_name(category='metal')
        with self.assertRaises(ValueError):
            self.fake.mineral_name(state='XX')
        with self.assertRaises(ValueError):
            self.fake.mineral_name(category='gema', state='AC')

    def test_constructor_resolution(self):
        fake = Faker(locale='pt_BR', providers=['faker_geoscience.minerals'])
        self.assertTrue(fake.gemstone_name())
