# Hospital Resource Allocation Management System (Banker's Algorithm)

## 1. Introduction
The Hospital Resource Allocation Management System is a Python-based application designed to simulate the safe allocation of critical medical resources—Ventilators, ICU Beds, and Medical Staff—across hospital departments.
Departments hold current allocations and submit additional resource requests as patient demand fluctuates.
The system uses Dijkstra's Banker's Algorithm to determine whether requests can be granted safely without causing a deadlock.

## 2. Problem Statement
In a busy hospital, patient inflow is unpredictable, and multiple departments (Emergency, Cardiology, and Surgery) compete for finite critical resources.
A naive allocation strategy grants requests as they arrive without checking future maximum needs, which can leave the hospital in a deadlock state where no department can complete its tasks.
This project implements a deadlock-avoidance strategy that guarantees all departments can finish safely while handling sudden emergency surges.

## 3. Operating System Concept Used
Deadlock Avoidance using Banker's Algorithm (Safety Algorithm and Resource-Request Algorithm).
The algorithm is implemented manually in Python using standard lists and functions without external libraries.

## 4. Features
- Display Allocation, Need, Max, and Available resource matrices
- Check whether the current hospital state is safe
- Compute and display valid safe execution sequences
- Validate incoming department requests against Need and Available constraints
- Automatic rollback when a request leads to an unsafe state (deadlock risk)
- Simulate sudden emergency surges and resource reallocation strategies

## 5. Resource Pool & Matrix Summary

| Department | Allocation (V, B, S) | Need (V, B, S) | Max (V, B, S) |
| :--- | :--- | :--- | :--- |
| Emergency | [3, 5, 4] | [4, 2, 5] | [7, 7, 9] |
| Cardiology | [2, 3, 5] | [3, 5, 2] | [5, 8, 7] |
| Surgery | [2, 4, 6] | [2, 3, 3] | [4, 7, 9] |

- **Total Resources:** Ventilators = 10, ICU Beds = 15, Medical Staff = 20
- **Initial Available Resources:** [3, 3, 5]
- **Current State:** SAFE
- **Valid Safe Sequences:**
  - `Surgery -> Emergency -> Cardiology`
  - `Surgery -> Cardiology -> Emergency`

This is an educational simulation.

## 6. Technologies Used
- Python 3
- Operating Systems Concepts (Deadlock Avoidance, Banker's Algorithm)
- Git and GitHub

## 7. Project Structure
    OS_Bankers_Project/
    ├── hospital_banker.py
    ├── Hospital_Bankers_Algorithm.pptx
    └── README.md

## 8. Time Complexity

| Operation | Complexity (n = departments, m = resource types) |
| :--- | :--- |
| Calculate Max Matrix | O(n * m) |
| Display Matrices | O(n * m) |
| Safety State Check | O(n^2 * m) |
| Resource Request & Rollback | O(n^2 * m) |

## 9. Team Members

| Name | USN | Responsibility |
| :--- | :--- | :--- |
| Harsha Deep Saa S | 26UGDS0727 | Banker's Algorithm & Safety Check |
| Chethan Gowda TL | 26UGDS0732 | Surge Simulation & Testing |
| Kishan KR | 1DS25AI049 | OS Concepts & Matrix Formulation |
| Amith Shetty M | 1DS25AI010 | Presentation & Documentation |

## 10. How to Run
Navigate to the project folder:

    cd OS_Bankers_Project

Run on Windows:

    python hospital_banker.py

Run on macOS / Linux:

    python3 hospital_banker.py

## 11. Future Enhancements
- Graphical user interface for live ICU resource monitoring
- Real-time patient inflow simulation
- Persistent data storage for allocation history
- Detailed automated reports
