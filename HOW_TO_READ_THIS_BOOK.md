# How to Read This Book

This book is designed to be **read and worked through**, not simply read from beginning to end.
You will follow Maya, a junior data analyst at SmartMart, as she takes a real-world dataset from
raw records to useful business insights.

Throughout the book, you will work with the same SmartMart datasets that Maya uses. The examples,
data-cleaning tasks, calculations, visualizations, and business questions are connected, so
**download the companion files before you begin Chapter 1.**

## 1. Download the Companion Files

Download all companion files from the **SmartMart Companion Files** page:

**[Download the SmartMart Companion Files](https://YOUR-COMPANION-URL-HERE)**

The package contains:

- **`smartmart_sales.csv`** — the main dataset used throughout the book.
- **`customers.csv`** — the customer lookup table used in Chapter 13.
- **`products.csv`** — the product lookup table used in Chapter 13.
- **`DATA_DICTIONARY.md`** — a reference guide to the dataset structure and data-quality issues.
- **`generate_smartmart_data.py`** — an optional script for regenerating the datasets.

## 2. Set Up Python

You can use Google Colab or Jupyter Notebook/JupyterLab.

If you are new to Python, Google Colab is the easiest place to start because it runs in a browser.
When you reach the data-analysis chapters, upload the SmartMart CSV files into your notebook
environment.

## 3. Follow the Chapters in Order

The chapters are deliberately connected.

You begin with data and your Python workspace, then move through Python fundamentals, NumPy and
pandas, exploration, filtering, cleaning, transformation, analysis, visualization, and finally
a complete guided project.

The learning journey is:

**Explore → Clean → Transform → Analyse → Visualize → Decide**

The problems you discover during exploration are deliberately revisited and fixed later. This is
why you should keep the original `smartmart_sales.csv` unchanged until the relevant chapters
teach you how to clean it.

## 4. Learn by Doing

For each chapter:

1. Read the explanation.
2. Open your Python notebook.
3. Run the example code.
4. Examine the output.
5. Experiment by changing the code.
6. Ask what the result means before moving on.

Do not worry if your first attempts produce errors. Debugging and questioning the data are part of
learning data analysis.

By Chapter 17, you will bring together the techniques learned throughout the book to complete a
SmartMart sales analysis from a raw CSV file to a management-ready report.

## One Final Tip

**Don't just copy the code — think like an analyst.**

Before running a command, ask:

> **What question am I trying to answer?**

The code is the tool. The goal is to understand the data, find the evidence, and turn that evidence
into an insight that can support a decision.
