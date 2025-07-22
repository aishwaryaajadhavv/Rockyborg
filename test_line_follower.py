import unittest
import numpy as np
from unittest.mock import MagicMock
from collections import deque

# Simulate key constants and logic from your main code
WIDTH = 640
STEERING_GAIN = 0.9
FORWARD_SPEED = 0.28
MIN_SPEED = 0.19

def compute_steering_and_speed(cx, width=WIDTH, gain=STEERING_GAIN):
    error = cx - (width // 2)
    steering = max(-1.0, min(1.0, (error / (width // 2)) * gain))

    abs_error = abs(error)
    curve_factor = min(1.0, 1.0 - (abs_error / (width // 2)))
    speed = max(MIN_SPEED, FORWARD_SPEED * curve_factor)

    return round(steering, 2), round(speed, 2)

class TestLineFollowerLogic(unittest.TestCase):

    def test_centered_line(self):
        cx = WIDTH // 2  # Perfectly centered
        steering, speed = compute_steering_and_speed(cx)
        self.assertEqual(steering, 0.0)
        self.assertAlmostEqual(speed, FORWARD_SPEED, places=2)

    def test_left_shift(self):
        cx = WIDTH // 4  # Line to the left
        steering, speed = compute_steering_and_speed(cx)
        self.assertLess(steering, 0)
        self.assertLess(speed, FORWARD_SPEED)

    def test_right_shift(self):
        cx = WIDTH * 3 // 4  # Line to the right
        steering, speed = compute_steering_and_speed(cx)
        self.assertGreater(steering, 0)
        self.assertLess(speed, FORWARD_SPEED)

    def test_edge_case_extreme_left(self):
        cx = 0  # Far left
        steering, speed = compute_steering_and_speed(cx)
        self.assertEqual(steering, -0.9)
        self.assertEqual(speed, MIN_SPEED)

    def test_edge_case_extreme_right(self):
        cx = WIDTH  # Far right
        steering, speed = compute_steering_and_speed(cx)
        self.assertEqual(steering, 0.9)
        self.assertEqual(speed, MIN_SPEED)

if __name__ == "__main__":
    unittest.main()
