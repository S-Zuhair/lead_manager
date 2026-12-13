
def import_leads(Leads, rows):
    added = 0
    skipped = 0

    for row in rows:
        name = (row.get("Name") or "").strip()

        if not name:
            print("Skipped row: Empty name.")
            skipped += 1
            continue

        if any(lead["Name"].lower() == name.lower() for lead in Leads):
            print(f"Skipped {name}: Duplicate name.")
            skipped += 1
            continue

        try:
            budget = validate_budget((row.get("Budget") or "").strip())

        except ValueError as error:
            print(f"Skipped {name}: {error}")
            skipped += 1
            continue

        classification = classify(budget)

        Leads.append({
            "Name": name,
            "Budget": budget,
            "Classification": classification
        })

        added += 1

    print("\nImport Report")
    print(f"Added: {added}")
    print(f"Skipped: {skipped}")

def add_lead(Leads):
    while True:
        name = input("Name: ").strip()

        if not name:
            print("Name cannot be empty.")
            continue

        found = False

        for lead in Leads:
            if lead["Name"].lower() == name.lower():
                print("The name already exists.")
                found = True

        if found == False:
            break

    while True:
        try:
            budget=validate_budget((input("Enter budget: ")).strip())
            break

        except ValueError as error:
            print(error)

    status = classify(budget)

    lead = {
        "Name": name,
        "Budget": budget,
        "Classification": status
    }

    Leads.append(lead)
    print("Lead added successfully!")


def validate_budget(text):
    try:
        number = int(text)
    except ValueError:
        raise ValueError("Please enter a valid positive integer.")

    if number <= 0:
        raise ValueError("Budget must be positive.")
    return number


    


def classify(budget):
    if budget >= 100000:
        state = "Hot"
    elif budget >= 50000:
        state = "Warm"
    else:
        state = "Cold"

    return state



def list_leads(Leads):
    if Leads:
        for lead in (Leads):
            display_lead(lead)
    else:
        print("The list is empty.")


def display_lead(lead):
    print(f"Name: {lead['Name']}")
    print(f"Budget: {lead['Budget']}")
    print(f"Classification: {lead['Classification']}")
    print("-------------------------")


def search(Leads):
    if Leads:
        leadName = input("Enter the lead name: ").strip()
        if not leadName:
            print("Lead name cannot be empty.")
            return

        found = False

        for lead in (Leads):
            if leadName.lower() in lead["Name"].lower():
                found = True
                display_lead(lead)

        if found == False:
            print("The lead does not exist.")

    else:
        print("The list is empty.")


def show_summary(Leads):
    if Leads:
        hotLeads = count_lead_types(Leads, "Hot")
        print(f"Number of hot leads is {hotLeads}")

        warmLeads = count_lead_types(Leads, "Warm")
        print(f"Number of warm leads is {warmLeads}")

        coldLeads = count_lead_types(Leads, "Cold")
        print(f"Number of cold leads is {coldLeads}")

        totalLeads = len(Leads)
        print(f"Total number of leads is {totalLeads}")

        totalBudget = sum_budget(Leads)
        averageBudget = totalBudget / totalLeads

        print(f"The average budget of leads is {averageBudget:.2f}")

        highest_budget(Leads)

    else:
        print("There are no leads.")

def count_lead_types(Leads, leadsClass):
    count = 0

    for lead in Leads:
        if lead["Classification"] == leadsClass:
            count += 1

    return count


def sum_budget(Leads):
    total = 0

    for lead in Leads:
        total += lead["Budget"]

    return total


def highest_budget(Leads):
    highest = 0

    for lead in Leads:
        if lead["Budget"] > highest:
            highest = lead["Budget"]

    print("The lead with the highest budget:")

    for lead in Leads:
        if lead["Budget"] == highest:
            display_lead(lead)


def verify(max_choice):
    while True:
        try:
            num = int(input("Your choice: "))

            while num < 1 or num > max_choice:
                print(f"Please enter a number between 1 and {max_choice}.")
                num = int(input("Your choice: "))

            break

        except ValueError:
            print("Enter a valid number.")

    return num

