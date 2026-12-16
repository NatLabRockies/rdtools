import unittest
import numpy as np
import pandas as pd
import pytest

from rdtools.aggregation import aggregation_insol


class AggregationTestCase(unittest.TestCase):
    '''Unit tests for aggregation module'''

    def setUp(self):
        ind = pd.date_range('2015-01-01', '2015-01-02 23:59', freq='12h')

        self.insol = pd.Series(data=[500, 1000, 500, 1000], index=ind)
        self.energy = pd.Series(data=[1.0, 4, 1.0, 4], index=ind)

        self.aggregated = aggregation_insol(self.energy, self.insol, frequency='D')

    # Test for the expected energy waited result
    def test_aggregation_insol(self):
        self.assertTrue((self.aggregated == 3.0).all())

    # Test for expected aggregation frequency
    def test_aggregation_freq(self):
        self.assertEqual(str(self.aggregated.index.freq), '<Day>')


def test_aggregation_insol_missing_energy():
    # A missing normalized energy value must not add its insolation to the
    # denominator: the remaining points all have a normalized energy of 1.0
    ind = pd.date_range('2015-01-01 10:00', periods=4, freq='h')
    energy = pd.Series([1.0, np.nan, 1.0, 1.0], index=ind)
    insol = pd.Series([500.0, 500.0, 500.0, 500.0], index=ind)
    aggregated = aggregation_insol(energy, insol, frequency='D')
    assert aggregated.iloc[0] == pytest.approx(1.0)


def test_aggregation_insol_all_energy_missing():
    # a period without any normalized energy value is NaN, not zero
    ind = pd.date_range('2015-01-01', '2015-01-02 23:59', freq='12h')
    energy = pd.Series([np.nan, np.nan, 1.0, 1.0], index=ind)
    insol = pd.Series([500.0, 1000.0, 500.0, 1000.0], index=ind)
    aggregated = aggregation_insol(energy, insol, frequency='D')
    assert np.isnan(aggregated.iloc[0])
    assert aggregated.iloc[1] == pytest.approx(1.0)


if __name__ == '__main__':
    unittest.main()
