"""
Operating Systems Project - Problem Statement 1
Menu-Driven Hospital Resource Allocation using Banker's Algorithm

Team Members:
- 26UGDS0727 : HARSHA DEEP SAA S
- 26UGDS0732 : CHETHAN GOWDA TL
"""

from copy import deepcopy


def read_int_vector(prompt, expected_len):
    """Read a space-separated list of non-negative integers."""
    while True:
        raw = input(prompt).strip().split()
        if len(raw) != expected_len:
            print(f"  Error: Please enter exactly {expected_len} integers separated by spaces.")
            continue
        try:
            values = [int(x) for x in raw]
            if any(v < 0 for v in values):
                print("  Error: Values cannot be negative.")
                continue
            return values
        except ValueError:
            print("  Error: Invalid input. Enter integers only.")


def calculate_max_matrix(allocation, need):
    """Compute Max[i][j] = Allocation[i][j] + Need[i][j]."""
    return [
        [allocation[i][j] + need[i][j] for j in range(len(allocation[i]))]
        for i in range(len(allocation))
    ]


def print_state(departments, total_resources, available, allocation, need):
    """Display Allocation, Need, Max, and Available matrices."""
    max_matrix = calculate_max_matrix(allocation, need)
    print("\n" + "=" * 72)
    print(f"{'Index':<6} {'Department':<14} {'Allocation':<16} {'Need':<16} {'Max':<16}")
    print("-" * 72)
    for i, dept in enumerate(departments):
        print(
            f"{i:<6} {dept:<14} {str(allocation[i]):<16} {str(need[i]):<16} {str(max_matrix[i]):<16}"
        )
    print("-" * 72)
    print(f"Total Hospital Resources : {total_resources}")
    print(f"Available Resources      : {available}")
    print("=" * 72)


def is_safe_state(departments, available, allocation, need):
    """Return (True, safe_sequence) if safe, else (False, [])."""
    num_depts = len(departments)
    num_res = len(available)

    work = available.copy()
    finish = [False] * num_depts
    safe_sequence = []

    while len(safe_sequence) < num_depts:
        allocated_in_pass = False
        for i in range(num_depts):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(num_res)):
                for j in range(num_res):
                    work[j] += allocation[i][j]
                finish[i] = True
                safe_sequence.append(departments[i])
                allocated_in_pass = True
        if not allocated_in_pass:
            return False, []

    return True, safe_sequence


def request_resources(dept_idx, request, departments, available, allocation, need):
    """Validate request, tentatively allocate, and roll back if unsafe."""
    dept_name = departments[dept_idx]
    num_res = len(available)

    if any(request[j] > need[dept_idx][j] for j in range(num_res)):
        print(f"-> DENIED: Request exceeds {dept_name}'s declared Need {need[dept_idx]}.")
        return False

    if any(request[j] > available[j] for j in range(num_res)):
        print(f"-> WAIT: Insufficient Available resources {available}.")
        return False

    prev_avail = available.copy()
    prev_alloc = deepcopy(allocation)
    prev_need = deepcopy(need)

    for j in range(num_res):
        available[j] -= request[j]
        allocation[dept_idx][j] += request[j]
        need[dept_idx][j] -= request[j]

    safe, seq = is_safe_state(departments, available, allocation, need)
    if safe:
        print("-> GRANTED: System remains SAFE.")
        print(f"-> Safe Sequence: {' -> '.join(seq)}")
        return True
    else:
        available[:] = prev_avail
        allocation[:] = prev_alloc
        need[:] = prev_need
        print("-> REJECTED (Rolled Back): Request leads to an UNSAFE state (deadlock risk).")
        return False


def release_resources(dept_idx, release, departments, available, allocation, need):
    """Release/reallocate resources from a department back to Available."""
    dept_name = departments[dept_idx]
    num_res = len(available)

    if any(release[j] > allocation[dept_idx][j] for j in range(num_res)):
        print(f"-> DENIED: Cannot release more than {dept_name}'s Allocation {allocation[dept_idx]}.")
        return False

    for j in range(num_res):
        allocation[dept_idx][j] -= release[j]
        need[dept_idx][j] += release[j]
        available[j] += release[j]

    print(f"-> RELEASED {release} from {dept_name}. Updated Available: {available}")
    return True


def load_default_data():
    """Load Problem Statement 1 default hospital dataset."""
    departments = ["Emergency", "Cardiology", "Surgery"]
    total_resources = [10, 15, 20]
    allocation = [
        [3, 5, 4],
        [2, 3, 5],
        [2, 4, 6],
    ]
    need = [
        [4, 2, 5],
        [3, 5, 2],
        [2, 3, 3],
    ]
    available = [3, 3, 5]
    return departments, total_resources, available, allocation, need


def load_custom_data():
    """Prompt the user to enter custom departments, totals, and matrices."""
    while True:
        try:
            num_depts = int(input("Enter number of departments: ").strip())
            num_res = int(input("Enter number of resource types: ").strip())
            if num_depts <= 0 or num_res <= 0:
                print("  Counts must be positive integers.")
                continue
            break
        except ValueError:
            print("  Invalid input. Enter integers only.")

    departments = []
    for i in range(num_depts):
        name = input(f"Enter name of Department {i + 1}: ").strip()
        departments.append(name or f"Dept_{i + 1}")

    total_resources = read_int_vector(
        f"Enter Total Resources ({num_res} space-separated values): ", num_res
    )

    allocation = []
    need = []
    for dept in departments:
        alloc_row = read_int_vector(f"  {dept} Allocation ({num_res} values): ", num_res)
        need_row = read_int_vector(f"  {dept} Additional Need ({num_res} values): ", num_res)
        allocation.append(alloc_row)
        need.append(need_row)

    available = [
        total_resources[j] - sum(allocation[i][j] for i in range(num_depts))
        for j in range(num_res)
    ]
    if any(a < 0 for a in available):
        print("Error: Total allocated resources exceed total capacity. Reverting to default data.")
        return load_default_data()

    return departments, total_resources, available, allocation, need


def choose_department(departments):
    """Display department indices and read a valid selection."""
    for idx, dept in enumerate(departments):
        print(f"  [{idx}] {dept}")
    try:
        dept_idx = int(input("Select department index: ").strip())
        if 0 <= dept_idx < len(departments):
            return dept_idx
    except ValueError:
        pass
    print("Invalid department index.")
    return None


def main():
    print("=== Hospital Resource Allocation System (Banker's Algorithm) ===")
    print("Setup Mode: [1] Load Problem Statement 1 Data  [2] Enter Custom Data")
    setup = input("Choose setup mode (1 or 2): ").strip()
    if setup == "2":
        departments, total_resources, available, allocation, need = load_custom_data()
    else:
        departments, total_resources, available, allocation, need = load_default_data()
        print("Loaded Problem Statement 1 hospital data.")

    num_res = len(available)

    while True:
        print("\n---------------- MAIN MENU ----------------")
        print("1. Display Matrices (Allocation, Need, Max, Available)")
        print("2. Check Safe State & Safe Sequence")
        print("3. Request Resources for a Department")
        print("4. Release / Reallocate Resources from a Department")
        print("5. Reset to Default Problem Statement 1 Data")
        print("6. Exit")
        print("-------------------------------------------")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            print_state(departments, total_resources, available, allocation, need)
        elif choice == "2":
            safe, seq = is_safe_state(departments, available, allocation, need)
            if safe:
                print("\nResult: System is in a SAFE state.")
                print(f"Safe Sequence: {' -> '.join(seq)}")
            else:
                print("\nResult: System is in an UNSAFE state (deadlock risk).")
        elif choice == "3":
            dept_idx = choose_department(departments)
            if dept_idx is not None:
                req = read_int_vector(
                    f"Enter request for {departments[dept_idx]} ({num_res} values): ", num_res
                )
                request_resources(dept_idx, req, departments, available, allocation, need)
        elif choice == "4":
            dept_idx = choose_department(departments)
            if dept_idx is not None:
                rel = read_int_vector(
                    f"Enter resources to release from {departments[dept_idx]} ({num_res} values): ",
                    num_res,
                )
                release_resources(dept_idx, rel, departments, available, allocation, need)
        elif choice == "5":
            departments, total_resources, available, allocation, need = load_default_data()
            num_res = len(available)
            print("Reset to Problem Statement 1 default data.")
        elif choice == "6":
            print("Exiting Hospital Resource Allocation System.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()