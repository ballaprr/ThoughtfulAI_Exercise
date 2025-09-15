# Package Sorter

A simple Python utility that classifies packages based on their size and weight as **STANDARD**, **SPECIAL**, or **REJECTED**.

---

## Overview

This script determines whether a package is **bulky**, **heavy**, or both:

- **Bulky** if  
  - volume ≥ `1,000,000` cubic units **or**  
  - any dimension ≥ `150`

- **Heavy** if  
  - mass ≥ `20`

**Classification rules:**

| Bulky | Heavy | Result     |
|-------|-------|-------------|
| ❌     | ❌     | `STANDARD` |
| ✅     | ❌     | `SPECIAL`  |
| ❌     | ✅     | `SPECIAL`  |
| ✅     | ✅     | `REJECTED` |

---

## How to Run
Run the script using:

   ```bash
   python3 ThoughtfulAI_sort.py
