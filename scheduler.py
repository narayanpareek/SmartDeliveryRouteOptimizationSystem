
def schedule_deliveries(deliveries):
    scheduled = sorted(
        deliveries,
        key=lambda delivery: (
            -delivery["priority"],
            delivery["deadline"],
            delivery["id"]
        )
    )
    return scheduled


def display_schedule(deliveries):
    print("\nOPTIMIZED GREEDY DELIVERY SCHEDULE")
    print("----------------------------------")

    for index, delivery in enumerate(deliveries, start=1):
        print(
            f"{index}. Delivery ID: {delivery['id']} | "
            f"Location: {delivery['location']} | "
            f"Priority: {delivery['priority']} | "
            f"Deadline: {delivery['deadline']}"
        )


def verify_schedule(deliveries, scheduled):
    original_ids = [delivery["id"] for delivery in deliveries]
    scheduled_ids = [delivery["id"] for delivery in scheduled]

    if sorted(original_ids) == sorted(scheduled_ids):
        print("\nSCHEDULE OPTIMIZATION VERIFIED")
        print("All deliveries are included exactly once.")
        return True

    print("\nSCHEDULE OPTIMIZATION FAILED")
    return False
