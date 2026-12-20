


import sqlite3


def setup_database():
    # Connect to the database
    conn = sqlite3.connect('retirement.db')
    cursor = conn.cursor()

    # Create the tables
    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS Employee
                   (
                       EmployeeID
                       INTEGER
                       PRIMARY
                       KEY,
                       Name
                       TEXT
                   )
                   ''')

    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS Pay
                   (
                       EmployeeID
                       INTEGER,
                       Year
                       INTEGER,
                       Earnings
                       REAL
                   )
                   ''')

    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS SocialSecurityMin
                   (
                       Year
                       INTEGER
                       PRIMARY
                       KEY,
                       Minimum
                       REAL
                   )
                   ''')


    cursor.execute("SELECT COUNT(*) FROM Employee")
    row = cursor.fetchone()

    if row is not None and row[0] == 0:
        try:
            #  Employee.txt
            with open('Employee.txt', 'r') as f:
                next(f)
                for line in f:
                    data = line.strip().split(',')
                    cursor.execute("INSERT INTO Employee (EmployeeID, Name) VALUES (?, ?)", data)

            # Pay.txt
            with open('Pay.txt', 'r') as f:
                next(f)
                for line in f:
                    data = line.strip().split(',')
                    cursor.execute("INSERT INTO Pay (EmployeeID, Year, Earnings) VALUES (?, ?, ?)", data)

            #  SocialSecurityMinimum.txt
            with open('SocialSecurityMinimum.txt', 'r') as f:
                next(f)
                for line in f:
                    data = line.strip().split(',')
                    cursor.execute("INSERT INTO SocialSecurityMin (Year, Minimum) VALUES (?, ?)", data)

            conn.commit()
            print("Data imported successfully.")

        except FileNotFoundError as e:
            print(f"Error: Could not find a text file. {e}")
        except Exception as e:
            print(f"An unexpected error occurred during import: {e}")
    else:
        print("Database already contains data. Skipping import.")

    return conn, cursor


def generate_report(conn, cursor):
    # sorts in alphabetical by first name then year
    query = '''
            SELECT Employee.Name, Pay.Year, Pay.Earnings, SocialSecurityMin.Minimum
            FROM Employee
                     JOIN Pay ON Employee.EmployeeID = Pay.EmployeeID
                     JOIN SocialSecurityMin ON Pay.Year = SocialSecurityMin.Year
            ORDER BY Employee.Name ASC, Pay.Year ASC \
            '''

    cursor.execute(query)
    records = cursor.fetchall()

    #this is for the first row
    print(f"{'Employee Name':<15} {'Year':<8} {'Earnings':<12} {'Minimum':<12} {'Include'}")

    for row in records:
        name, year, earnings, minimum = row

        if earnings >= minimum:
            result = "Yes"
        else:
            result = "No"

        earnings_fmt = f"{earnings:,.2f}"
        minimum_fmt = f"{minimum:,.2f}"

        print(f"{name:<15} {year:<8} {earnings_fmt:<12} {minimum_fmt:<12} {result}")

if __name__ == '__main__':
    #first part executes
    connection, db_cursor = setup_database()
    #second part
    generate_report(connection, db_cursor)

    connection.close()