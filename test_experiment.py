import csv
import tempfile
import unittest
from pathlib import Path

from experiment import Instance, round_and_repair, run
from InstanceReaderKP import Instance as Reader


class KnapsackTests(unittest.TestCase):
    def test_rounding_and_repair(self):
        items = {1: dict(weight=2, profit=5), 2: dict(weight=4, profit=6),
                 3: dict(weight=1, profit=9)}
        values = {1: 1, 2: 0.75, 3: 0.5}
        self.assertEqual(round_and_repair(items, 6, values), [2, 1])
        self.assertEqual(round_and_repair(items, 5, values), [1])
        self.assertEqual(round_and_repair(items, 0, values), [])

    def test_instance_round_trip(self):
        instance = Instance(50, 993)
        with tempfile.TemporaryDirectory() as folder:
            path = instance.write_instance(folder)
            self.assertEqual(Reader(folder, path.name).read_instance(),
                             instance.create_instance())

    def test_course_instances(self):
        with Path(__file__).with_name("IP_LP_KP_Output.csv").open() as stream:
            expected = [(int(r["b"]), int(r["objVal_IP"])) for r in csv.DictReader(stream)]
        results = run()
        self.assertEqual([(r["capacity"], r["ip_profit"]) for r in results], expected)
        for r in results:
            self.assertLessEqual(r["rounded_weight"], r["capacity"])
            self.assertLessEqual(r["rounded_profit"], r["ip_profit"])
            self.assertLessEqual(r["ip_profit"], r["lp_bound"])
