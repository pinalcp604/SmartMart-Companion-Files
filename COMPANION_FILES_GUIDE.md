# Companion Files Guide

## What each file does

### smartmart_sales.csv
The main SmartMart transaction dataset. It contains 1,875 rows and is the primary dataset
used throughout the book.

### customers.csv
A 450-row customer lookup table containing customer details. It is used when the book
introduces merge/join operations in Chapter 13.

### products.csv
A 26-row product lookup table containing product, category, supplier, and cost information.
It is also used in Chapter 13.

### DATA_DICTIONARY.md
The reference document for the SmartMart datasets. Use it when you need to understand a
column, its type, or the intentional data-quality issues in the data.

### generate_smartmart_data.py
The optional Python generator used to create the three datasets. Readers do not need this
script to complete the book.

## Chapter workflow

The book progressively moves through:

**Question → Data → Inspect → Clean → Transform → Analyse → Visualize → Insight → Decision**

The same main dataset is intentionally carried through this workflow. Problems discovered
during exploration become learning opportunities in later chapters.

## Recommended reader workflow

For each chapter:

1. Read the explanation.
2. Open a Python notebook.
3. Load the required dataset.
4. Type or run the example code.
5. Examine the output.
6. Change values or commands and experiment.
7. Ask what the result means.
8. Continue to the next section.

Do not replace the original messy sales dataset with a cleaned copy before completing the
cleaning chapters. The data-quality issues are deliberately part of the teaching design.
