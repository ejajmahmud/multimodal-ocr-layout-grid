"""CLI for Multimodal OCR Layout Grid."""
import argparse
import json
from .core import OcrWordBox, reconstruct_ocr_layout


def main():
    parser = argparse.ArgumentParser(description="Reconstruct reading order from OCR boxes")
    parser.add_argument("--gap", type=float, default=40.0)
    args = parser.parse_args()

    boxes = [
        OcrWordBox("Total:", 10, 50, 50, 65),
        OcrWordBox("$99.50", 150, 52, 200, 67),
        OcrWordBox("Date:", 10, 20, 45, 35),
        OcrWordBox("2026-11-28", 150, 21, 220, 36),
    ]
    res = reconstruct_ocr_layout(boxes, column_gap_px=args.gap)
    print(json.dumps({"lines": res.lines, "key_values": res.key_values}, indent=2))


if __name__ == "__main__":
    main()
