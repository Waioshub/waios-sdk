import unittest
from waios_sdk import observation

class Events(unittest.TestCase):
    def test_observation(self):
        p = {'value':391}
        e = observation('experiment',p)
        p['value'] = 0
        self.assertEqual(e['payload']['value'],391)
        self.assertEqual(e['schema'],'waios.observation.v1')
    def test_invalid(self):
        with self.assertRaises(ValueError): observation('',{})
