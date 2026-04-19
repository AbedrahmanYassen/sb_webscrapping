
import csv


def store_to_csv(data, filename="result_1.csv"):

    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        fieldnames = ["name"]  # These must match your dictionary keys
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()  # Write the header row
        writer.writerows(data) # Write all data rows

    print(f"Data successfully saved to {filename}")


import csv

def list_to_csv(data, filename="output.csv"):
    """
    Converts a list (or list of lists) into a CSV file.
    """
    try:
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            
            # Check if the first item is a list (nested list)
            if any(isinstance(i, list) for i in data):
                writer.writerows(data)
            else:
                # If it's a flat list, we write it as a single row
                writer.writerow(data)
                
        print(f"Success! Data saved to {filename}")
    except Exception as e:
        print(f"An error occurred: {e}")

# --- Example Usage ---
# 1. A list of rows (nested list)
my_data = [
    ["Name", "Age", "City"],
    ["Alice", 30, "New York"],
    ["Bob", 25, "Los Angeles"]
]

list_to_csv(my_data, "users.csv")
import csv

def map_to_csv(data_map, filename="output.csv"):
    """
    Converts a map {"col_name": str, "values": []} to a CSV file.
    """
    header = data_map.get("col_name")
    rows = data_map.get("values", [])

    try:
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            
            # Write the header first
            writer.writerow([header])
            
            # Write the values (each as its own row)
            for value in rows:
                writer.writerow([value])
                
        print(f"File '{filename}' created successfully.")
    except Exception as e:
        print(f"Error: {e}")

# --- Example Usage ---
my_map = {
    "col_name": "Product_ID",
    "values": ["A123", "B456", "C789", "D012"]
}

map_to_csv(my_map, "products.csv")
