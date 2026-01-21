
import csv


def store_to_csv(data, filename="google_maps_results.csv"):

    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        fieldnames = ["name", "location", "phone"]  # These must match your dictionary keys
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()  # Write the header row
        writer.writerows(data) # Write all data rows

    print(f"Data successfully saved to {filename}")
