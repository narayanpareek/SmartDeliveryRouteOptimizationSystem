
def search_delivery(deliveries, delivery_id):
    for delivery in deliveries:
        if delivery["id"] == delivery_id:
            return delivery

    return None


def display_delivery(delivery):
    if delivery is None:
        print("\nDelivery not found.")
        return

    print("\nDELIVERY DETAILS")
    print("----------------")
    print("Delivery ID:", delivery["id"])
    print("Location:", delivery["location"])
    print("Priority:", delivery["priority"])
    print("Deadline:", delivery["deadline"])
