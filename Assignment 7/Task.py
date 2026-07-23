import psycopg2
def create_database():
    try:
        conn = psycopg2.connect(
            dbname="postgres",
            user="postgres",
            password="ABDULMALIKXD",
            host="localhost",
            port="5432"
        )
        conn.autocommit = True
        cursor = conn.cursor()
        cursor.execute("CREATE DATABASE company;")
        print("Database 'company' created successfully.")
        conn.close()

    except psycopg2.errors.DuplicateDatabase:
        print("Database 'company' already exists.")
    except Exception as e:
        print("Error:", e)


def create_table():
    conn = psycopg2.connect(
        dbname="company",
        user="postgres",
        password="ABDULMALIKXD",
        host="localhost",
        port="5432"
    )
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees(
            Name TEXT,
            ID INT PRIMARY KEY,
            Age INT
        );
    """)
    conn.commit()
    print("Table created successfully.")
    conn.close()

def insert_data():
    conn = psycopg2.connect(
        dbname="company",
        user="postgres",
        password="ABDULMALIKXD",
        host="localhost",
        port="5432"
    )
    cursor = conn.cursor()
    name = input("Enter Name : ")
    emp_id = int(input("Enter ID : "))
    age = int(input("Enter Age : "))
    query = """
        INSERT INTO employees(Name, ID, Age)
        VALUES (%s, %s, %s);
    """
    cursor.execute(query, (name, emp_id, age))
    conn.commit()
    print("Data inserted successfully.")
    conn.close()

def display_data():
    conn = psycopg2.connect(
        dbname="company",
        user="postgres",
        password="ABDULMALIKXD",
        host="localhost",
        port="5432"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees;")
    records = cursor.fetchall()
    print("\nEmployee Records")
    for row in records:
        print(row)
    conn.close()

def search_employee():
    conn = psycopg2.connect(
        dbname="company",
        user="postgres",
        password="ABDULMALIKXD",
        host="localhost",
        port="5432"
    )
    cursor = conn.cursor()
    emp_id = int(input("Enter Employee ID to Search: "))
    cursor.execute("SELECT * FROM employees WHERE ID = %s;", (emp_id,))
    result = cursor.fetchall()
    if result:
        print("\nEmployee Found:")
        for row in result:
            print(row)
    else:
        print("No employee found.")
    conn.close()

def truncate_table():
    conn = psycopg2.connect(
        dbname="company",
        user="postgres",
        password="ABDULMALIKXD",
        host="localhost",
        port="5432"
    )
    cursor = conn.cursor()
    choice = input("Are you sure you want to delete all records? (yes/no): ")
    if choice.lower() == "yes":
        cursor.execute("TRUNCATE TABLE employees;")
        conn.commit()
        print("All records deleted successfully.")
    else:
        print("Operation cancelled.")
    conn.close()

create_database()
create_table()

while True:
    print("1. Insert Data")
    print("2. Display All Employees")
    print("3. Search Employee by ID")
    print("4. Truncate Table")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        insert_data()
    elif choice == "2":
        display_data()
    elif choice == "3":
        search_employee()
    elif choice == "4":
        truncate_table()
    elif choice == "5":
        print("Program Closed.")
        break
    else:
        print("Invalid Choice! Please try again.")