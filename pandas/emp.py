
import pandas as pd
import MySQLdb

emp = {
    'Emp_name': ['kumar', 'hari', 'krishan', 'mohan', 'ravi'],
    'Emp_id': [101, 102, 103, 104, 105],
    'Emp_salary': [25000, 35000, 45000, 55000, 65000],
    'Emp_age': [23, 24, 25, 24, 23]
}

df = pd.DataFrame(emp)


class pandas_db:

    # Database Connection
    def __init__(self):
        try:
            self.con = MySQLdb.connect(
                user='root',
                host='localhost',
                password='manikanta@556'
            )

            self.cursor = self.con.cursor()

            sql = "CREATE DATABASE IF NOT EXISTS pandas_data_base"
            self.cursor.execute(sql)

            self.cursor.execute("USE pandas_data_base")

            print("Database connected successfully")

        except Exception as ex:
            print("Connection Error:", ex)

    # Create Table
    def create_table(self):
        try:
            sql = '''
            CREATE TABLE IF NOT EXISTS pd_emp(
                emp_name VARCHAR(50),
                emp_id INT PRIMARY KEY,
                emp_salary INT,
                emp_age INT
            )
            '''

            self.cursor.execute(sql)
            self.con.commit()

            print("Table created successfully")

        except Exception as ex:
            print("Error:", ex)

    # DataFrame to MySQL
    def dataframe_to_sql(self):
        try:
            sql = '''
            INSERT INTO pd_emp
            VALUES (%s, %s, %s, %s)
            '''

            data = df.values.tolist()

            self.cursor.executemany(sql, data)
            self.con.commit()

            print("Data inserted successfully")

        except Exception as ex:
            self.con.rollback()
            print("Error:", ex)

    # MySQL to Pandas using fetchall()
    def sql_to_dataframe(self):
        try:
            sql = "SELECT * FROM pd_emp"

            self.cursor.execute(sql)

            result = self.cursor.fetchall()

            columns = [
                'Emp_name', 'Emp_id',
                'Emp_salary', 'Emp_age'
            ]

            df1 = pd.DataFrame(result, columns=columns)

            print("\n------ MySQL to Pandas ------")
            print(df1)

            return df1

        except Exception as ex:
            print("Error:", ex)

    # Selected Columns and Export to Excel
    def selected_columns(self):
        try:
            sql = '''
            SELECT emp_name, emp_salary
            FROM pd_emp
            '''

            self.cursor.execute(sql)

            result = self.cursor.fetchall()

            columns = ['Emp_name', 'Emp_salary']

            df2 = pd.DataFrame(result, columns=columns)

            print("\n------ Selected Columns ------")
            print(df2)

            # Export to Excel
            df2.to_excel(
                'data_from_sql.xlsx',
                index=False
            )

            print("\nExcel file created successfully!")
            print("File name: data_from_sql.xlsx")

            return df2

        except Exception as ex:
            print("Error:", ex)

    # Close Connection
    def close_connection(self):
        self.cursor.close()
        self.con.close()

        print("Connection closed")


obj = pandas_db()
while True:

    print('''
    -------- MENU --------
    1) Create table
    2) DataFrame to SQL
    3) SQL to DataFrame
    4) Selected Columns to DataFrame
       and Excel
    5) Exit
    ''')

    n = int(input("Enter your choice: "))

    if n == 1:
        obj.create_table()

    elif n == 2:
        obj.dataframe_to_sql()

    elif n == 3:
        obj.sql_to_dataframe()

    elif n == 4:
        obj.selected_columns()

    elif n == 5:
        obj.close_connection()
        break

    else:
        print("Invalid choice")
     