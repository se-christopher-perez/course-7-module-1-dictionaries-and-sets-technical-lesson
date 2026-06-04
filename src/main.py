from customers.customer_manager import CustomerManager

# Initial dictionary of customers (students will enhance this later)
customers = {
    "cust_101": {"name": "Alice", "location": "New York", "purchases": ["Laptop", "Mouse"]},
    "cust_102": {"name": "Bob", "location": "Los Angeles", "purchases": ["Phone", "Charger"]},
    "cust_103": {"name": "Charlie", "location": "New York", "purchases": ["Tablet", "Headphones"]}
}

customer_manager = CustomerManager(customers)

print("\nAll Customers:")
customer_manager.display_customers()

# Filtering is not yet implemented (students will add it)
print("\nFiltered Customers: (Not Implemented Yet)")

# Unique locations are not yet implemented (students will add them)
print("\nUnique Locations: (Not Implemented Yet)")

def display_customers(customer_db):
    print("\nCustomer Records:")
    for cust_id, details in customer_db.items():
        print(f"ID: {cust_id} | Name: {details['name']} | Location: {details['location']} | Purchases: {details['purchases']}")

display_customers(customers)

def filter_customers_by_city(customer_db, city):
    filtered_customers = {cust_id: details for cust_id, details in customer_db.items() if details["location"].lower() == city.lower()}
    
    if filtered_customers:
        print(f"\nCustomers in {city}:")
        display_customers(filtered_customers)
    else:
        print(f"\nNo customers found in {city}.")

filter_customers_by_city(customers, "New York")

customer_locations = {customer["location"] for customer in customers.values()}
print("\nUnique Customer Locations:", customer_locations)

def update_customer_location(customer_db, customer_id, new_location):
    if customer_id in customer_db:
        old_location = customer_db[customer_id]["location"]
        customer_db[customer_id]["location"] = new_location
        print(f"\nUpdated {customer_db[customer_id]['name']}'s location from {old_location} to {new_location}.")
    else:
        print("\nCustomer not found.")

update_customer_location(customers, "cust_102", "San Francisco")

# Recalculate unique locations
customer_locations = {customer["location"] for customer in customers.values()}
print("\nUpdated Unique Locations:", customer_locations)
