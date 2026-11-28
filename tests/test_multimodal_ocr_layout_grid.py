import unittest
from multimodal_ocr_layout_grid import OcrWordBox, reconstruct_ocr_layout


class TestMultimodalOcrLayoutGrid(unittest.TestCase):
    def test_sorts_skewed_rows_and_extracts_kv_columns(self):
        boxes = [
            OcrWordBox("$120.00", 200, 54, 260, 72),
            OcrWordBox("Amount", 10, 50, 70, 68),
            OcrWordBox("Due:", 75, 51, 105, 69),
            OcrWordBox("Header", 10, 10, 80, 28),
        ]
        res = reconstruct_ocr_layout(boxes, column_gap_px=40.0)
        self.assertEqual(res.lines[0], "Header")
        self.assertEqual(res.lines[1], "Amount Due: | $120.00")
        self.assertEqual(res.key_values["Amount Due"], "$120.00")


if __name__ == "__main__":
    unittest.main()
