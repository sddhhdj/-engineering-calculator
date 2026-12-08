import unittest

from engineering_calculator import (
    calculate_voltage,
    calculate_current,
    calculate_resistance,
    calculate_power,
    convert_voltage,
    convert_current,
    convert_resistance,
)


class TestOhmsLaw(unittest.TestCase):
    def test_voltage(self):
        self.assertEqual(calculate_voltage(2, 10), 20)

    def test_current(self):
        self.assertEqual(calculate_current(12, 4), 3)

    def test_resistance(self):
        self.assertEqual(calculate_resistance(12, 3), 4)

    def test_power(self):
        self.assertEqual(calculate_power(12, 2), 24)

    def test_zero_resistance_is_rejected_for_current(self):
        with self.assertRaises(ValueError):
            calculate_current(12, 0)

    def test_negative_values_are_rejected(self):
        with self.assertRaises(ValueError):
            calculate_voltage(-1, 10)


class TestUnitConversion(unittest.TestCase):
    def test_voltage_v_to_mv(self):
        self.assertEqual(convert_voltage(2, "V", "mV"), 2000)

    def test_current_a_to_ma(self):
        self.assertEqual(convert_current(1.5, "A", "mA"), 1500)

    def test_resistance_kohm_to_ohm(self):
        self.assertEqual(convert_resistance(2, "kΩ", "Ω"), 2000)

    def test_unknown_unit_is_rejected(self):
        with self.assertRaises(ValueError):
            convert_voltage(1, "V", "amp")


if __name__ == "__main__":
    unittest.main()
