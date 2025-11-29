# DEK Page Cleaner

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Institution: TU Darmstadt](https://img.shields.io/badge/TU-Darmstadt-black)](https://www.tu-darmstadt.de/)

**DEK Page Cleaner** is a CLI tool designed for the post-processing of PageXML files exported from eScriptorium. It serves as a bridge between raw HTR (Handwritten Text Recognition) output and scientifically reliable text data.

## Context

This tool is part of the *Digital Editing Toolkit* and developed by the **Fachgebiet Digitale Editorik und Kulturgeschichte des Mittelalters** (Digital Editing and Medieval Cultural History) at **TU Darmstadt**, in cooperation with the **Academy of Sciences and Literature | Mainz** (Project: *Burchards Dekret Digital*).

### The Datafication Workflow
The *DEK Page Cleaner* is part of a larger machine learning pipeline for the datafication of historical documents:
1.  **Automated Extraction:** Layout Analysis and HTR (e.g., via eScriptorium).
2.  **Post-Processing (This Tool):** Cleaning segmentation artifacts and normalizing text for consistency.
3.  **Semantic Enrichment:** Named Entity Recognition (NER), Entity Linking, and historical language modeling.
4.  **Analysis:** Enabling complex queries via Knowledge Graphs and Retrieval-Augmented Generation (RAG).

## Features

* **Layout Cleaning (Structure):** Automatically detects and removes empty `TextRegions` (artifacts/noise) that contain no `TextLines`, reducing file size and dataset pollution.
* **Text Normalization (Content):** Corrects HTR-specific characters based on a customizable map (e.g., normalizing long-s `ſ` to `s`, expanding Tironian notes `⁊` to `et`).
* **Analysis:** Generates inventories of Region Types and Unicode characters to identify OCR errors before cleaning.
* **Configurable:** Uses a project-specific `replacements.json` to adapt to different manuscripts or time periods.

## Installation

You can install the tool directly from GitHub:

```bash
pip install git+[https://github.com/michaelscho/DEK-Page-Cleaner.git](https://github.com/michaelscho/DEK-Page-Cleaner.git)
```

## Usage
Navigate to your data directory and run the tool. It will automatically detect PageXML files and create a configuration file if none exists.

```bash
# Run in the current directory
dek-clean

# Or specify a target directory
dek-clean /path/to/your/pagexml/files
```

### The Interactive Pipeline

The tool provides a menu-driven interface:

1. Analyze Regions: Check which region types are detected as empty.

2. Clean Layout: Remove empty regions (requires user confirmation).

3. Analyze Characters: View a frequency list of special characters (Ligatures, Scribal abbreviations).

4. Normalize Text: Apply rules from replacements.json to the text content.

## Configuration
On the first run, a `replacements.json` file is created in your data folder. You can edit this file to define your own normalization rules:

```JSON
{
  "ſ": "s",
  "⁊": "et",
  "&": "et",
  "æ": "ae"
}
```

## License
Distributed under the MIT License.

## Citation

If you use this tool in your research, please cite it as follows:

**BibTeX:**
```bibtex
@software{dek_page_cleaner,
  author = {Schonhardt, Michael},
  title = {{DEK Page Cleaner}},
  organization = {Fachgebiet Digitale Editorik und Kulturgeschichte des Mittelalters, TU Darmstadt},
  year = {2025},
  url = {[https://github.com/michaelscho/DEK-Page-Cleaner](https://github.com/michaelscho/DEK-Page-Cleaner)},
  note = {ORCID: 0000-0002-2750-1900}
}
