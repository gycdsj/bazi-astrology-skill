"""晚子时（23:00-23:59）日柱应算次日。"""
import unittest

from bazi_simple import bazi_dayun


class LateZiHourTest(unittest.TestCase):
    def _day_pillar(self, year, month, day, hour, minute=30):
        calc = bazi_dayun()
        calc.year = year
        calc.month = month
        calc.day = day
        calc.hour = hour
        calc.minute = minute
        _, zhus = calc.get_bazi()
        return zhus[2][0] + zhus[2][1]

    def test_late_zi_uses_next_day_pillar(self):
        """25日23:30 的日柱应与 26日00:30 一致。"""
        late_zi = self._day_pillar(2024, 6, 25, 23, 30)
        early_zi = self._day_pillar(2024, 6, 26, 0, 30)
        same_day_evening = self._day_pillar(2024, 6, 25, 22, 30)

        self.assertEqual(late_zi, early_zi)
        self.assertNotEqual(late_zi, same_day_evening)

    def test_late_zi_still_uses_zi_time_branch(self):
        calc = bazi_dayun()
        calc.year = 2024
        calc.month = 6
        calc.day = 25
        calc.hour = 23
        calc.minute = 30
        _, zhus = calc.get_bazi()
        self.assertEqual(zhus[3][1], "子")


if __name__ == "__main__":
    unittest.main()
