# ============================================================
#       SOFTWARE BUG TRACKING SYSTEM
# ============================================================

def get_input():
    """Collect all bug information from the user."""

    print("=" * 60)
    print("    🐛  SOFTWARE BUG TRACKING SYSTEM  🐛")
    print("=" * 60)
    print()

    # --- Basic Bug Information ---
    project_name = input("Enter the project name: ")
    bug_id = input("Enter the bug ID: ")
    bug_description = input("Enter the bug description: ")

    # --- Severity Score (1–5) ---
    while True:
        try:
            severity = int(input("Enter the bug severity score (1–5): "))
            if 1 <= severity <= 5:
                break
            else:
                print("⚠  Severity must be between 1 and 5. Please try again.")
        except ValueError:
            print("⚠  Please enter a valid integer.")

    # --- Estimated Hours ---
    while True:
        try:
            estimated_hours = float(input("Enter the estimated hours required to fix the bug: "))
            if estimated_hours > 0:
                break
            else:
                print("⚠  Hours must be greater than 0. Please try again.")
        except ValueError:
            print("⚠  Please enter a valid number.")

    # --- Developer's Hourly Rate ---
    while True:
        try:
            hourly_rate = float(input("Enter the developer's hourly rate ($): "))
            if hourly_rate > 0:
                break
            else:
                print("⚠  Hourly rate must be greater than 0. Please try again.")
        except ValueError:
            print("⚠  Please enter a valid number.")

    # --- Reproducible? ---
    while True:
        reproducible_input = input("Is the bug reproducible? (yes/no): ").strip().lower()
        if reproducible_input in ("yes", "no"):
            reproducible = (reproducible_input == "yes")
            break
        else:
            print("⚠  Please enter 'yes' or 'no'.")

    return project_name, bug_id, bug_description, severity, estimated_hours, hourly_rate, reproducible


def calculate_costs(estimated_hours, hourly_rate):
    """Calculate fixing cost, testing time, and total time/cost."""

    # Estimated fixing cost
    fixing_cost = estimated_hours * hourly_rate

    # Testing time is 25% of the fixing hours
    testing_time = estimated_hours * 0.25

    # Total estimated development time (fixing + testing)
    total_time = estimated_hours + testing_time

    # Total estimated cost (total time × hourly rate)
    total_cost = total_time * hourly_rate

    return fixing_cost, testing_time, total_time, total_cost


def evaluate_bug(severity, estimated_hours, total_cost, reproducible):
    """Use comparison operators to evaluate the bug status."""

    # Is the bug critical? (severity >= 4)
    is_critical = severity >= 4

    # Does fixing require more than 8 hours?
    requires_long_fix = estimated_hours > 8

    # Does total estimated cost exceed $1,000?
    cost_exceeds_budget = total_cost > 1000

    # Does the bug require urgent attention? (critical AND reproducible)
    requires_urgent_attention = is_critical and reproducible

    return is_critical, requires_long_fix, cost_exceeds_budget, requires_urgent_attention


def get_severity_label(severity):
    """Return a human-readable label for the severity score."""
    labels = {
        1: "Low",
        2: "Minor",
        3: "Moderate",
        4: "High",
        5: "Critical"
    }
    return labels.get(severity, "Unknown")


def display_report(project_name, bug_id, bug_description, severity,
                   estimated_hours, hourly_rate, reproducible,
                   fixing_cost, testing_time, total_time, total_cost,
                   is_critical, requires_long_fix, cost_exceeds_budget,
                   requires_urgent_attention):
    """Display a formatted bug report using f-strings."""

    severity_label = get_severity_label(severity)

    print()
    print("=" * 60)
    print("            📋  BUG REPORT  📋")
    print("=" * 60)
    print()
    print(f"  Project Name       : {project_name}")
    print(f"  Bug ID             : {bug_id}")
    print(f"  Description        : {bug_description}")
    print(f"  Severity           : {severity}/5 ({severity_label})")
    print(f"  Reproducible       : {'Yes' if reproducible else 'No'}")
    print()
    print("-" * 60)
    print("            💰  COST & TIME ANALYSIS  💰")
    print("-" * 60)
    print()
    print(f"  Developer Hourly Rate  : ${hourly_rate:,.2f}")
    print(f"  Estimated Fixing Hours : {estimated_hours:.2f} hrs")
    print(f"  Estimated Fixing Cost  : ${fixing_cost:,.2f}")
    print()
    print(f"  Testing Time (25%)     : {testing_time:.2f} hrs")
    print()
    print(f"  Total Development Time : {total_time:.2f} hrs")
    print(f"  Total Estimated Cost   : ${total_cost:,.2f}")
    print()
    print("-" * 60)
    print("            🔍  EVALUATION RESULTS  🔍")
    print("-" * 60)
    print()
    print(f"  Is the bug critical (severity ≥ 4)?")
    print(f"      ➜ {'✅ YES — This is a critical bug.' if is_critical else '❌ NO — Severity is below critical threshold.'}")
    print()
    print(f"  Does fixing require more than 8 hours?")
    print(f"      ➜ {'✅ YES — Extended effort needed.' if requires_long_fix else '❌ NO — Can be resolved within 8 hours.'}")
    print()
    print(f"  Does total estimated cost exceed $1,000?")
    print(f"      ➜ {'✅ YES — Cost exceeds $1,000 budget threshold.' if cost_exceeds_budget else '❌ NO — Cost is within $1,000 budget.'}")
    print()
    print(f"  Does the bug require urgent attention (critical & reproducible)?")
    print(f"      ➜ {'🚨 YES — URGENT: This bug is critical AND reproducible!' if requires_urgent_attention else '❌ NO — Does not meet urgent attention criteria.'}")
    print()
    print("=" * 60)

    # Priority recommendation
    if requires_urgent_attention:
        print("  ⚡  PRIORITY: IMMEDIATE ACTION REQUIRED")
    elif is_critical:
        print("  ⚡  PRIORITY: HIGH — Address in current sprint")
    elif requires_long_fix or cost_exceeds_budget:
        print("  ⚡  PRIORITY: MEDIUM — Schedule for upcoming sprint")
    else:
        print("  ⚡  PRIORITY: LOW — Can be addressed in backlog")

    print("=" * 60)
    print()


def main():
    """Main function to run the Bug Tracking System."""

    # Step 1: Collect input
    project_name, bug_id, bug_description, severity, estimated_hours, hourly_rate, reproducible = get_input()

    # Step 2: Calculate costs and time
    fixing_cost, testing_time, total_time, total_cost = calculate_costs(estimated_hours, hourly_rate)

    # Step 3: Evaluate the bug using comparison operators
    is_critical, requires_long_fix, cost_exceeds_budget, requires_urgent_attention = evaluate_bug(
        severity, estimated_hours, total_cost, reproducible
    )

    # Step 4: Display the formatted bug report
    display_report(
        project_name, bug_id, bug_description, severity,
        estimated_hours, hourly_rate, reproducible,
        fixing_cost, testing_time, total_time, total_cost,
        is_critical, requires_long_fix, cost_exceeds_budget,
        requires_urgent_attention
    )


if __name__ == "__main__":
    main()
