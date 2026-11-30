
from datetime import datetime


def validate_deliveries(deliveries, graph):
    errors = []
    delivery_ids = set()

    for delivery in deliveries:
        delivery_id = delivery.get("id")
        location = delivery.get("location")
        priority = delivery.get("priority")
        deadline = delivery.get("deadline")

        if delivery_id in delivery_ids:
            errors.append(f"Duplicate delivery ID: {delivery_id}")
        else:
            delivery_ids.add(delivery_id)

        if location not in graph.adjacency_list:
            errors.append(f"Invalid location for delivery {delivery_id}")

        if not isinstance(priority, int) or priority not in (1, 2, 3):
            errors.append(f"Invalid priority for delivery {delivery_id}")

        try:
            if not isinstance(deadline, str):
                raise ValueError
            datetime.strptime(deadline, "%H:%M")
        except ValueError:
            errors.append(f"Invalid deadline for delivery {delivery_id}")

    if errors:
        print("\nDELIVERY VALIDATION FAILED")
        for error in errors:
            print("-", error)
        return False

    print("\nDELIVERY VALIDATION SUCCESSFUL")
    print("All delivery records are valid.")
    return True
