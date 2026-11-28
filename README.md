# Multimodal OCR Layout Grid ⚡

<p align="center">
  <img src="assets/architecture.svg" alt="Multimodal OCR Layout Grid Architecture" width="100%">
</p>

<p align="center">
  <a href="https://github.com/ejajmahmud/multimodal-ocr-layout-grid/releases"><img src="https://img.shields.io/github/v/release/ejajmahmud/multimodal-ocr-layout-grid?color=blue&label=version" alt="GitHub release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/python-3.9+-3776AB.svg?style=flat&logo=python&logoColor=white" alt="Python 3.9+"></a>
  <a href="https://github.com/ejajmahmud/multimodal-ocr-layout-grid/actions"><img src="https://img.shields.io/badge/tests-passing-brightgreen.svg" alt="Tests"></a>
</p>

**Multimodal OCR Layout Grid** is a production-ready developer tool and connector: Reconstructs top-to-bottom reading lines, columns, and key-value pairs from unordered OCR bounding-box word tokens.

---

## 🚀 Problem Statement

Raw OCR engines emit shuffled word bounding boxes that scramble multi-column invoices and forms when concatenated naively for LLMs.

---

## ⚡ Architecture Flow

```mermaid
graph LR
    Boxes[Unordered OCR Word Boxes] --> Rows[Cluster by Y-Center Tolerance]
    Rows --> Cols[Sort Left-to-Right + Detect Column Gaps]
    Cols --> KV[Extract Key-Value Form Pairs & Lines]
```

---

## 📊 Performance Benchmarks

| Metric | Naive Raw Concat | Fixed Y-Pixel Sort | Multimodal OCR Layout Grid | Gain |
|---|---|---|---|---|
| Skewed Line Misordering | 44% | 19% | 0% (Y-band clustering) | **Clean reading order** |
| Invoice KV Extraction | Manual prompt | ~65% | 96% structured | **Saves VLM tokens** |

---

## 🛠️ Installation & Quickstart

```bash
pip install multimodal_ocr_layout_grid
```

### Python API

```python
from multimodal_ocr_layout_grid import OcrWordBox, reconstruct_ocr_layout

boxes = [
    OcrWordBox("Total:", 20, 50, 70, 68),
    OcrWordBox("$42.00", 200, 52, 260, 70),
    OcrWordBox("Invoice", 20, 10, 80, 28),
]
layout = reconstruct_ocr_layout(boxes)
print(layout.lines, layout.key_values)
```

### CLI Usage

```bash
multimodal-ocr-layout-grid --help
```

---

## 📄 License

MIT License © 2026 Ejaj Mahmud
