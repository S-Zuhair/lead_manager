import json
import csv

def import_csv(filename):
    rows = []

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                rows.append(row)

    except FileNotFoundError:
        print(f"File '{filename}' was not found.")
        return []

    return rows

def export_csv(leads, filename="leads_export.csv"):
    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["Name", "Budget", "Classification"])
        writer.writeheader()
        writer.writerows(leads)



def save_file(leads):
    with open("Leads.json", "w") as file:
        json.dump(leads, file, indent=4)


def read_file():
    try:
        with open ("Leads.json","r") as file:
            return json.load(file)
    except FileNotFoundError:
        return[]

import os

def file_exists():
    return os.path.exists("Leads.json")






