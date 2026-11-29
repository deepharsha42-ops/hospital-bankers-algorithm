"""
Operating Systems Project - Problem Statement 1
Hospital Resource Allocation using Banker's Algorithm

Team Members:
- 26UGDS0727 : HARSHA DEEP SAA S
- 26UGDS0732 : CHETHAN GOWDA TL
- 1DS25AI049 : KISHAN KR
- 1DS25AI010 : AMITH SHETTY M
"""

from copy import deepcopy


RESOURCE_NAMES = ["Ventilators", "ICU Beds", "Medical Staff"]


def calculate_max_matrix(allocation, need):
    """Compute Max[i][j] = Allocation[i][j] + Need[i][j]."""
    return [
        [allocation[i][j] + need[i][j] for j in range(len(allocation[i]))]
        for i in range(len(allocation))
    ]


def print_state(departments, total_resources, available, allocation, need):
    """Display the current hospital resource matrices in a clean table."""
    max_matrix = calculate_max_matrix(allocation, need)
    print("\n" + "=" * 72)
    print(f"{'Department':<14} {'Allocation (V,B,S)':<20} {'Need (V,B,S)':<16} {'Max (V,B,S)':<16}")
    print("-" * 72)
    for i, dept in enumerate(departments):
        print(
            f"{dept:<14} {str(allocation[i]):<20} {str(need[i]):<16} {str(max_matrix[i]):<16}"
        )
    print("-" * 72)
    print(f"Total Hospital Resources : {total_resources}")
    print(f"Available Resources      : {available}")
    print("=" * 72)


def is_safe_state(departments, available, allocation, need):
    """
    Banker's Safety Algorithm.
    Returns (True, safe_sequence) if a safe sequence exists, else (False, []).
    """
    num_depts = len(departments)
    num_res = len(available)

    work = available.copy()
    finish = [False] * num_depts
    safe_sequence = []

    while len(safe_sequence) < num_depts:
        allocated_in_pass = False
        for i in range(num_depts):
            if not finish[i]:
                if all(need[i][j] <= work[j] for j in range(num_res)):
                    for j in range(num_res):
                        work[j] += allocation[i][j]
                    finish[i] = True
                    safe_sequence.append(departments[i])
                    allocated_in_pass = True
        if not allocated_in_pass:
            return False, []

    return True, safe_sequence


def request_resources(dept_idx, request, departments, available, allocation, need):
    """
    Banker's Resource-Request Algorithm.
    Validates request against Need and Available, tentatively allocates,
    and rolls back if the resulting state is unsafe.
    """
    dept_name = departments[dept_idx]
    num_res = len(available)

    print(f"\n[Request] {dept_name} requests {request}")

    if any(request[j] > need[dept_idx][j] for j in range(num_res)):
        print(f"  -> DENIED: Request exceeds {dept_name}'s declared Need {need[dept_idx]}.")
        return False

    if any(request[j] > available[j] for j in range(num_res)):
        print(f"  -> WAIT: Insufficient resources. Available is {available}.")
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
        print("  -> GRANTED: System remains SAFE.")
        print(f"  -> Safe Sequence: {' -> '.join(seq)}")
        return True
    else:
        available[:] = prev_avail
        allocation[:] = prev_alloc
        need[:] = prev_need
        print("  -> REJECTED (Rolled Back): Granting this request leads to an UNSAFE state (deadlock risk).")
        return False


def main():
    departments = ["Emergency", "Cardiology", "Surgery"]
    total_resources = [10, 15, 20]  # [Ventilators, ICU Beds, Medical Staff]

    # Initial Allocation and Need ("may request up to X more")
    allocation = [
        [3, 5, 4],  # Emergency
        [2, 3, 5],  # Cardiology
        [2, 4, 6],  # Surgery
    ]
    need = [
        [4, 2, 5],  # Emergency
        [3, 5, 2],  # Cardiology
        [2, 3, 3],  # Surgery
    ]
    available = [3, 3, 5]

    print("CASE 1: INITIAL HOSPITAL RESOURCE STATE")
    print_state(departments, total_resources, available, allocation, need)

    safe, seq = is_safe_state(departments, available, allocation, need)
    if safe:
        print("\nResult: System is in a SAFE state.")
        print(f"Safe Sequence: {' -> '.join(seq)}")
    else:
        print("\nResult: System is in an UNSAFE state.")

    print("\n" + "-" * 72)
    print("CASE 2: SUDDEN EMERGENCY SURGE (UNSAFE STATE & ROLLBACK)")
    # Emergency requests [3, 2, 5] (<= Need [4, 2, 5] and <= Available [3, 3, 5]),
    # which leaves Available = [0, 1, 0] and triggers an UNSAFE state.
    request_resources(0, [3, 2, 5], departments, available, allocation, need)

    print("\n" + "-" * 72)
    print("CASE 3: REALLOCATION STRATEGY (DEFER SURGERY / PARTIAL GRANT)")
    # Surgery defers elective cases and releases [1, 1, 2] back to Available
    print("Action: Surgery defers elective cases and releases [1, 1, 2] to Available.")
    for j in range(len(available)):
        allocation[2][j] -= [1, 1, 2][j]
        need[2][j] += [1, 1, 2][j]
        available[j] += [1, 1, 2][j]

    print(f"Updated Available Pool: {available}")
    request_resources(0, [2, 2, 3], departments, available, allocation, need)
    print_state(departments, total_resources, available, allocation, need)


if __name__ == "__main__":
    main()