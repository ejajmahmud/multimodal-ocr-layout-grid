"""Clusters OCR word bounding boxes into reading lines, columns, and KV pairs."""
from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class OcrWordBox:
    text: str
    x1: float
    y1: float
    x2: float
    y2: float

    @property
    def cy(self) -> float:
        return (self.y1 + self.y2) / 2.0

    @property
    def height(self) -> float:
        return max(1.0, self.y2 - self.y1)


@dataclass
class OcrLayoutResult:
    lines: List[str]
    key_values: Dict[str, str] = field(default_factory=dict)


def reconstruct_ocr_layout(
    boxes: List[OcrWordBox],
    y_tolerance_ratio: float = 0.6,
    column_gap_px: float = 40.0,
) -> OcrLayoutResult:
    if not boxes:
        return OcrLayoutResult(lines=[], key_values={})

    sorted_y = sorted(boxes, key=lambda b: (b.cy, b.x1))
    rows: List[List[OcrWordBox]] = []
    for box in sorted_y:
        placed = False
        for row in rows:
            avg_cy = sum(b.cy for b in row) / len(row)
            avg_h = sum(b.height for b in row) / len(row)
            if abs(box.cy - avg_cy) <= avg_h * y_tolerance_ratio:
                row.append(box)
                placed = True
                break
        if not placed:
            rows.append([box])

    lines: List[str] = []
    key_values: Dict[str, str] = {}
    for row in rows:
        row.sort(key=lambda b: b.x1)
        segments: List[List[OcrWordBox]] = [[row[0]]]
        for prev, cur in zip(row, row[1:]):
            if (cur.x1 - prev.x2) >= column_gap_px:
                segments.append([cur])
            else:
                segments[-1].append(cur)

        seg_texts = [" ".join(w.text for w in seg) for seg in segments]
        lines.append(" | ".join(seg_texts) if len(seg_texts) > 1 else seg_texts[0])

        if len(seg_texts) == 2:
            k = seg_texts[0].rstrip(":").strip()
            v = seg_texts[1].strip()
            if k and v:
                key_values[k] = v
        elif len(seg_texts) == 1 and ":" in seg_texts[0]:
            k, v = seg_texts[0].split(":", 1)
            if k.strip() and v.strip():
                key_values[k.strip()] = v.strip()

    return OcrLayoutResult(lines=lines, key_values=key_values)
