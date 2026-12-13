
import leads
import storage


def main():
    if storage.file_exists():
        choice = input("Existing data found, load it? (y/n): ").lower().strip()

        if choice == "y":
            Leads = storage.read_file()
        else:
            Leads = []
    else:
        Leads = []

    x = 0
    max_choice=6

    while x != max_choice:
        print("1. Add lead")
        print("2. List Leads")
        print("3. Search by Name")
        print("4. Show Summary")
        print("5. Import CSV")
        print("6. Quit")

        x = leads.verify(max_choice)

        if x == 1:
            leads.add_lead(Leads)

        elif x == 2:
            leads.list_leads(Leads)

        elif x == 3:
            leads.search(Leads)

        elif x == 4:
            leads.show_summary(Leads)

        elif x == 5:
            rows = storage.import_csv("Leads.csv")
            leads.import_leads(Leads, rows)

        storage.save_file(Leads)

    print("The data stored in the file is:")
    leads.list_leads(storage.read_file())

    print("Goodbye!")


if __name__ == "__main__":
    main()
