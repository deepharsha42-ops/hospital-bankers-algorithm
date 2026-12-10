# OS_Bankers_Project — Hospital Resource Allocation via Banker's Algorithm

An Operating Systems project implementing **Dijkstra's Banker's Algorithm** in Python to manage critical hospital resources (Ventilators, ICU Beds, and Medical Staff) across concurrent departments while preventing deadlock.

## Team Members (Problem Statement 1)

| USN | Name |
| :--- | :--- |
| `26UGDS0727` | Harsha Deep Saa S |
| `26UGDS0732` | Chethan Gowda TL |
| `1DS25AI049` | Kishan KR |
| `1DS25AI010` | Amith Shetty M |

## Problem Overview

The hospital manages a fixed pool of critical resources:
- **Ventilators:** 10
- **ICU Beds:** 15
- **Medical Staff:** 20

Three departments (**Emergency**, **Cardiology**, and **Surgery**) hold initial allocations and may request additional resources:

| Department | Allocation (V, B, S) | Need (V, B, S) | Max (V, B, S) |
| :--- | :--- | :--- | :--- |
| **Emergency** | `[3, 5, 4]` | `[4, 2, 5]` | `[7, 7, 9]` |
| **Cardiology** | `[2, 3, 5]` | `[3, 5, 2]` | `[5, 8, 7]` |
| **Surgery** | `[2, 4, 6]` | `[2, 3, 3]` | `[4, 7, 9]` |

- **Initial Available Pool:** `[3, 3, 5]`

## Key Findings

- **System State:** **SAFE** (zero deadlock risk)
- **Valid Safe Sequences:**
  1. `Surgery -> Emergency -> Cardiology`
  2. `Surgery -> Cardiology -> Emergency`
- **Unsafe Surge Handling:** Requests that leave insufficient available resources for any department (e.g., Emergency requesting `[3, 2, 5]`) are automatically detected and rolled back.
- **Reallocation Strategy:** Deferring non-urgent Surgery capacity (`[1, 1, 2]`) restores a safe sequence for staged emergency requests.

## Repository Structure

```text
OS_Bankers_Project/
├── hospital_banker.py                 # Python implementation (Cases 1–3)
├── Hospital_Bankers_Algorithm.pptx    # Project presentation deck
└── README.md                          # Project documentation
```

## How to Run

1. Ensure **Python 3.8+** is installed (`python --version` or `python3 --version`). No external libraries are required.
2. Clone or open the `OS_Bankers_Project` folder in your terminal:
   ```bash
   cd OS_Bankers_Project
   ```
3. Run the simulation:
   ```bash
   python hospital_banker.py
   ```
   *(Use `python3 hospital_banker.py` on macOS/Linux.)*
