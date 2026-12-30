import unittest

import numpy as np
from image_checks import bgr_to_rgb, crop


class ImageChecksTest(unittest.TestCase):
    def test_channel_order(self):
        sample = np.array([[[10, 20, 30]]], dtype=np.uint8)
        rgb = bgr_to_rgb(sample)
        np.testing.assert_array_equal(rgb, [[[30, 20, 10]]])
        rgb[0, 0, 0] = 0
        self.assertEqual(sample[0, 0, 2], 30)

    def test_xy_order_and_copy(self):
        sample = np.arange(15).reshape(3, 5)
        result = crop(sample, x=2, y=1, width=2, height=2)
        np.testing.assert_array_equal(result, [[7, 8], [12, 13]])
        result[0, 0] = -1
        self.assertEqual(sample[1, 2], 7)

    def test_reject_invalid_shape_or_bounds(self):
        with self.assertRaises(ValueError):
            bgr_to_rgb(np.zeros((3, 3)))
        for params in [dict(x=-1, y=0, width=1, height=1),
                       dict(x=0, y=0, width=6, height=1),
                       dict(x=0, y=0, width=0, height=1)]:
            with self.assertRaises(ValueError):
                crop(np.zeros((3, 5)), **params)


if __name__ == "__main__":
    unittest.main()
