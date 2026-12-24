import unittest

from pid import PID


class TestPID(unittest.TestCase):
    def test_proporsional(self):
        pid = PID(kp=2.0, ki=0.0, kd=0.0)
        self.assertAlmostEqual(pid.update(10.0, 4.0, 0.1), 12.0)

    def test_batas_output(self):
        pid = PID(kp=10.0, ki=0.0, kd=0.0, output_limit=50.0)
        self.assertEqual(pid.update(100.0, 0.0, 0.1), 50.0)
        self.assertEqual(pid.update(-100.0, 0.0, 0.1), -50.0)

    def test_anti_windup(self):
        pid = PID(kp=1.0, ki=1.0, kd=0.0, output_limit=10.0)
        for _ in range(50):
            pid.update(100.0, 0.0, 0.1)
        self.assertAlmostEqual(pid.integral, 0.0)

if __name__ == "__main__":
    unittest.main()
