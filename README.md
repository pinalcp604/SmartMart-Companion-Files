# SmartMart Companion Files

Companion files for *Python for Data Analysis: From Raw Data to Insights*.

These files are used throughout the book's examples and guided analysis. Download the files
before starting Chapter 1.

## Download the files

| File | Purpose |
|---|---|
| [smartmart_sales.csv](datasets/smartmart_sales.csv) | Main sales dataset used throughout the book |
| [customers.csv](datasets/customers.csv) | Customer lookup table used in Chapter 13 |
| [products.csv](datasets/products.csv) | Product lookup table used in Chapter 13 |
| [DATA_DICTIONARY.md](reference/DATA_DICTIONARY.md) | Dataset structure, columns, and data-quality notes |
| [generate_smartmart_data.py](code/generate_smartmart_data.py) | Optional script for regenerating the three datasets |

## Recommended starting point

1. Download or clone this repository.
2. Read the book's **How to Read This Book** page.
3. Start with `smartmart_sales.csv`.
4. Keep the data dictionary nearby when you need to check a column.
5. Use the datasets as you work through the examples.
6. Use `generate_smartmart_data.py` only if you want to regenerate the datasets.

## Dataset notes

The main sales dataset intentionally contains data-quality problems that are used as teaching
examples later in the book, including missing values, duplicate rows, inconsistent labels,
mixed date formats, wrong data types, suspicious values, and revenue mismatches.

Do not "fix" the original `smartmart_sales.csv` before working through the book. The problems
are deliberate and are part of the learning sequence.

## Chapter-to-file guide

| Chapter | Main companion material |
|---|---|
| Chapters 1–2 | `smartmart_sales.csv` and Python workspace |
| Chapter 3 | Python examples; no additional dataset required |
| Chapter 4 | `smartmart_sales.csv` / numeric examples |
| Chapter 5 | `smartmart_sales.csv` |
| Chapter 6 | `smartmart_sales.csv` |
| Chapter 7 | `smartmart_sales.csv` |
| Chapter 8 | `smartmart_sales.csv` |
| Chapter 9 | `smartmart_sales.csv` |
| Chapter 10 | `smartmart_sales.csv` |
| Chapter 11 | `smartmart_sales.csv` |
| Chapter 12 | `smartmart_sales.csv` |
| Chapter 13 | `smartmart_sales.csv` + `customers.csv` + `products.csv` |
| Chapter 14 | `smartmart_sales.csv` |
| Chapter 15 | `smartmart_sales.csv` |
| Chapter 16 | `smartmart_sales.csv` |
| Chapter 17 | `smartmart_sales.csv` + supporting datasets |

## Reproducing the datasets

The optional generation script is in `code/generate_smartmart_data.py`.

Run it from a Python environment with pandas and NumPy installed. The script uses a fixed
random seed so the generated data is reproducible.

## Important

The files in this repository are companion materials for the book. Keep the filenames and
column names unchanged when following the examples, because the code in the book expects
these names.
