import sqlite3

def add_application():
    company = input("Company name: ")
    position = input("Position: ")
    date_applied = input("Date applied (YYYY-MM-DD): ")
    status = input("Status (Applied, Interview, Rejected, etc.): ")

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('''
    INSERT INTO applications (company, position, date_applied, status)
    VALUES (?, ?, ?, ?)
    ''', (company, position, date_applied, status))

    conn.commit()
    conn.close()

    print("Application saved!")

def view_applications():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM applications')
    rows = cursor.fetchall()

    if not rows:
        print("No applications found.")
    else:
        for row in rows:
            print(f"ID: {row[0]}, Company: {row[1]}, Position: {row[2]}, Date: {row[3]}, Status: {row[4]}")

    conn.close()


def update_status():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    app_id = input("Enter the ID of the application you want to update: ")
    new_status = input("Enter the new status: ")

    cursor.execute('''
    UPDATE applications
    SET status = ?
    WHERE id = ?
    ''', (new_status, app_id))

    conn.commit()
    conn.close()

    print("Application status updated.")

def delete_application():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    app_id = input("Enter the ID to delete: ")

    cursor.execute('DELETE FROM applications WHERE id = ?', (app_id,))

    conn.commit()
    conn.close()

    print(f'Appication {app_id} has been deleted')

def search_date():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    start_date = input("Enter the starting date (YYYY-MM-DD): ")
    end_date = input("Enter the end date (YYYY-MM-DD): ")

    cursor.execute('''
        SELECT id, company, position, date_applied, status
        FROM Applications
        WHERE date_applied >= ? AND date_applied <= ?
    ''', (start_date, end_date))

    rows = cursor.fetchall()

    if not rows:
        print("No applications found.")
    else:
        for row in rows:
            print(f"ID: {row[0]}, Company: {row[1]}, Position: {row[2]}, Date: {row[3]}, Status: {row[4]}")

    conn.commit()
    conn.close()

def search_company():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    company_name = input("Enter the Name of the Company: ")

    cursor.execute('''
        SELECT id, company, position, date_applied, status
        FROM Applications
        WHERE company = ? 
    ''', (company_name,))

    rows = cursor.fetchall()

    if not rows:
        print("No applications found.")
    else:
        for row in rows:
            print(f"ID: {row[0]}, Company: {row[1]}, Position: {row[2]}, Date: {row[3]}, Status: {row[4]}")

    conn.commit()
    conn.close()

def search_Position():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    job_position = input("Enter the Position you are searching for: ")

    cursor.execute('''
        SELECT id, company, position, date_applied, status
        FROM Applications
        WHERE position = ? 
    ''', (job_position,))

    rows = cursor.fetchall()

    if not rows:
        print("No applications found.")
    else:
        for row in rows:
            print(f"ID: {row[0]}, Company: {row[1]}, Position: {row[2]}, Date: {row[3]}, Status: {row[4]}")

    conn.commit()
    conn.close()



def search_status():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    app_status = input("Enter the application status you are searching for: ")

    cursor.execute('''
        SELECT id, company, position, date_applied, status
        FROM Applications
        WHERE status = ? 
    ''', (app_status,))

    rows = cursor.fetchall()

    if not rows:
        print("No applications found.")
    else:
        for row in rows:
            print(f"ID: {row[0]}, Company: {row[1]}, Position: {row[2]}, Date: {row[3]}, Status: {row[4]}")

    conn.commit()
    conn.close()

def search():
    print("Filter by these values: ")
    print("1. Company")
    print("2. Position")
    print("3. Date")
    print("4. Status")
    print("5. Exit")
    search_choice = input("What would you like to search for? Pick 1-5: ")
    if search_choice == '1':
        search_company()
    elif search_choice == '2':
        search_Position()
    elif search_choice == '3':
        search_date()
    elif search_choice == '4':
        search_status()
    elif search_choice == '5':
        print("Goodbye!")
        exit()
    else:
            print("invalid choice. Try again.")




def main():
    while True:
        print("=== Job Tracker ===")
        print("Press the corresponding number to choose your option:")
        print("1. Add new application")
        print("2. View all applications")
        print("3. Update application status")
        print("4. Delete an application")
        print("5. Search")
        print("6. Exit")
    
        choice = input("Choose a number 1-6: ")

        if choice == '1':
            add_application()
        elif choice == '2':
            view_applications()
        elif choice == '3':
            update_status()
        elif choice == '4':
            delete_application()
        elif choice == '5':
            search()
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("invalid choice. Try again.")


if __name__ == "__main__":
    main()
