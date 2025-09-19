import mysql.connector
from datetime import datetime

# Connecting to MySQL
mydp = mysql.connector.connect(
    host="localhost",
    user="root@localhost",
    passwd="root"
)

mycursor = mydp.cursor()

# Creating database "bbm"
try:
    mycursor.execute('CREATE DATABASE bbm')
except mysql.connector.Error as err:
    print(f"Database creation error: {err}")
    
# Opening database "bbm"
mycursor.execute('USE bbm')

# Creating table "donor"
try:
    mycursor.execute('''
        CREATE TABLE donor (
            Sno INT AUTO_INCREMENT,
            Name VARCHAR(50) NOT NULL,
            Blood_group VARCHAR(10) NOT NULL,
            Age INT,
            Phone_no BIGINT(15) NOT NULL,
            City VARCHAR(50),
            PRIMARY KEY (Sno, Phone_no)
        )
    ''')
except mysql.connector.Error as err:
    print(f"Table creation error: {err}")

# Displaying all profiles
def display_pro():
    mycursor.execute("SELECT * FROM donor")
    dis = mycursor.fetchall()
    print("---------------------------------------------------------------------")
    print(" Name \t\tBlood_group \tAge \tPhone_no \tCity")
    print("---------------------------------------------------------------------")
    for i in dis:
        print(f"{i[1]} \t\t {i[2]} \t\t {i[3]} \t {i[4]} \t {i[5]}")

# Displaying donations
def display_don():
    Name = input("Enter Your Name: ")
    mycursor.execute(f"SELECT * FROM adddonar WHERE Name='{Name}'")
    dis = mycursor.fetchall()
    if len(dis) == 0:
        print("~~~~~~~~~~~~~~~")
        print('NO DONATIONS!')
    else:
        print("-------------------------------------------------------------")
        print("Name \tBlood_group \tDate")
        print("-------------------------------------------------------------")
        for i in dis:
            print(f"{i[1]} \t {i[2]} \t\t {i[3]}")

# Creating table "adddonar"
try:
    mycursor.execute('''
        CREATE TABLE adddonar (
            Sno INT NOT NULL AUTO_INCREMENT,
            Name VARCHAR(50) NOT NULL,
            Blood_group VARCHAR(10),
            Date DATE,
            PRIMARY KEY(Sno)
        )
    ''')
except mysql.connector.Error as err:
    print(f"Table creation error: {err}")

# Getting date for donation
def dat():
    global date
    while True:
        da = input("Enter the Date [YYYY-MM-DD]: ")
        dl = da.split('-')
        try:
            if (len(dl[0]) == 4 and int(dl[0]) >= 2003 and 
                len(dl[1]) == 2 and 1 <= int(dl[1]) <= 12 and 
                len(dl[2]) == 2 and 1 <= int(dl[2]) <= 31):
                date = da
                break
        except (ValueError, IndexError):
            print("~~~~~~~~~~~")
            print('Invalid Format')
            print("~~~~~~~~~~~")

# Adding donation
def add():
    Name = input("Enter Your Name: ")
    Blood_Group = input("Enter your Blood Group: ")
    dat()
    mycursor.execute("INSERT INTO adddonar (Name, Blood_Group, Date) VALUES (%s, %s, %s)", (Name, Blood_Group, date))
    mydp.commit()
    print("------------------------")
    print("Successfully added..")
    print("------------------------")
    print('''***Thank you for donating blood!!! Just a few minutes of your time and a pint of your blood has changed so many lives. Not just of those receiving it, but of their loved ones as well***\n''')

# Updating name
def name():
    Phone_no = int(input("Enter Your Phone No: "))
    Name = input("Enter the Name to be updated: ")
    mycursor.execute("UPDATE donor SET Name = %s WHERE Phone_no = %s", (Name, Phone_no))
    mydp.commit()
    print("--------------------------------------------------------------------------")
    print(f"UPDATED TO--- {Name}!!")
    print("--------------------------------------------------------------------------")

# Updating blood group
def group():
    Phone_no = int(input("Enter Your Phone No: "))
    Blood_group = input("Enter new Blood Group: ")
    mycursor.execute("UPDATE donor SET Blood_group = %s WHERE Phone_no = %s", (Blood_group, Phone_no))
    mydp.commit()
    print("--------------------------------------------------------------------------")
    print(f"UPDATED TO--- {Blood_group}!!")
    print("--------------------------------------------------------------------------")

# Updating age
def age():
    Phone_no = int(input("Enter Your Phone No: "))
    Age = int(input("Enter the Age to be updated: "))
    mycursor.execute("UPDATE donor SET Age = %s WHERE Phone_no = %s", (Age, Phone_no))
    mydp.commit()
    print("--------------------------------------------------------------------------")
    print(f"UPDATED TO--- {Age}!!")
    print("--------------------------------------------------------------------------")

# Updating phone number
def phno():
    Phone_no = int(input("Enter Your Phone No: "))
    Phone_no1 = int(input("Enter Your Phone No to be UPDATED: "))
    mycursor.execute("UPDATE donor SET Phone_no = %s WHERE Phone_no = %s", (Phone_no1, Phone_no))
    mydp.commit()
    print("--------------------------------------------------------------------------")
    print(f"UPDATED TO--- {Phone_no1}!!")
    print("--------------------------------------------------------------------------")

# Updating city
def city():
    Phone_no = int(input("Enter Your Phone No: "))
    City = input("Enter Your City: ")
    mycursor.execute("UPDATE donor SET City = %s WHERE Phone_no = %s", (City, Phone_no))
    mydp.commit()
    print("--------------------------------------------------------------------------")
    print(f"UPDATED TO--- {City}!!")
    print("--------------------------------------------------------------------------")

# Data to be updated
def update():
    print("\n\n\t\t\t**********")
    print("\t\t\tUPDATION")
    print("\t\t\t**********\n")
    print("\t\t\t1. Update your Name")
    print("\t\t\t2. Update your Blood group")
    print("\t\t\t3. Update your Age")
    print("\t\t\t4. Update your Phone no")
    print("\t\t\t5. Update your City")
    print("\t\t\t6. Exit\n")
    th = int(input("Enter your choice (1-6): "))
    if th == 1:
        name()
    elif th == 2:
        group()
    elif th == 3:
        age()
    elif th == 4:
        phno()
    elif th == 5:
        city()
    elif th == 6:
        login()
    else:
        print("~~~~~~~~~~~~~")
        print("Invalid choice!!!\n")
        update()

# Deleting your donation
def dele():
    Name = input("Enter your Name: ")
    mycursor.execute("DELETE FROM adddonar WHERE Name = %s", (Name,))
    mydp.commit()
    print("------------------------------------------------")
    print("DELETED Your Donation Successfully!")
    print("------------------------------------------------")

# Getting profile details
def login():
    while True:
        print("\n\n\t\t\t*********")
        print("\t\t\tPROFILE")
        print("\t\t\t*********\n\t\t")
        print("\t\t\t1. View all profile")
        print("\t\t\t2. View your donations")
        print("\t\t\t3. Add donation")
        print("\t\t\t4. Update your profile")
        print("\t\t\t5. Delete your donation")
        print("\t\t\t6. Exit\n")
        sh = int(input("Enter your choice (1-6): "))
        if sh == 1:
            display_pro()
        elif sh == 2:
            display_don()
        elif sh == 3:
            add()
        elif sh == 4:
            update()
        elif sh == 5:
            dele()
        elif sh == 6:
            main()
        else:
            print("~~~~~~~~~~~~~")
            print("Invalid choice!!!!")
            login()

# Creating table "login"
try:
    mycursor.execute('''
        CREATE TABLE login (
            Sno INT NOT NULL AUTO_INCREMENT,
            user_name VARCHAR(50),
            password VARCHAR(10),
            PRIMARY KEY (Sno)
        )
    ''')
except mysql.connector.Error as err:
    print(f"Table creation error: {err}")

# Login details
def log():
    print("\n\n\t\t\t********")
    print("\t\t\tSIGN-IN")
    print("\t\t\t********\n\t\t")
    user_name = input("Enter Username: ")
    user_pwd = input("Enter password with at least 4 characters: ")
    mycursor.execute("INSERT INTO login (user_name, password) VALUES (%s, %s)", (user_name, user_pwd))
    mydp.commit()
    print("-------------------------")
    print("Sign-in Successful...")
    print("-------------------------\n")
    new_donar()

# Logout details
def delete():
    Phone_no = int(input("Enter Your Phone No: "))
    mycursor.execute("DELETE FROM donor WHERE Phone_no = %s", (Phone_no,))
    mydp.commit()
    print("-----------------------------------")
    print("LOGGED OUT Successfully!")
    print("-----------------------------------\n")
    main()

# Getting info from new donor
def new_donar():
    print("\n\n\t\t\t*******************")
    print("\t\t\tPERSONAL DETAILS")
    print("\t\t\t*******************\n\t\t")
    Name = input("Enter Your Name: ")
    Blood_Group = input("Enter your Blood Group: ")
    while True:
        Age = int(input("Enter Your Age: "))
        if 18 <= Age <= 65:
            break
        else:
            print("~~~~~~~~~~~~~~~~~")
            print("Not Eligible to Donate!")
            print("~~~~~~~~~~~~~~~~~")
    Phone_no = int(input("Enter Your Phone No: "))
    City = input("Enter Your City: ")
    mycursor.execute("INSERT INTO donor (Name, Blood_Group, Age, Phone_no, City) VALUES (%s, %s, %s, %s, %s)", (Name, Blood_Group, Age, Phone_no, City))
    mydp.commit()
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print(f"{Name} - Successfully registered!!!")
    print("\n")
    login()

# Accessing username & password for donation
def existing_donor():
    while True:
        print("\n\n\t\t\t*******")
        print("\t\t\tLOGIN")
        print("\t\t\t*******\n\t\t")
        user_name = input("Enter User name: ")
        user_pwd = input("Enter Password: ")
        mycursor.execute("SELECT * FROM login WHERE user_name = %s AND password = %s", (user_name, user_pwd))
        data = mycursor.fetchall()
        try:
            if data and user_name == data[0][1] and user_pwd == data[0][2]:
                print("~~~~~~~~~~")
                print("VERIFIED!")
                login()
            else:
                print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
                print("SORRY! INVALID USER NAME & PASSWORD!\n")
        except IndexError:
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            print("SORRY! INVALID USER NAME & PASSWORD!\n")
            continue

# Getting info from the user
def main():
    while True:
        print("\n\t\t\t~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("\t\t\t****WELCOME TO BLOOD BANK MANAGEMENT****")
        print("\t\t\t~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")
        print("\t\t\t1. Sign-in")
        print("\t\t\t2. Login")
        print("\t\t\t3. Log out")
        print("\t\t\t4. Exit\n")
        ch = int(input("Enter your choice (1-4): "))
        if ch == 1:
            log()
        elif ch == 2:
            existing_donor()
        elif ch == 3:
            delete()
        elif ch == 4:
            print("~~~~~~~~~")
            print('Exiting........')
            print("~~~~~~~~~")
            exit()
        else:
            print("~~~~~~~~~~~~~~")
            print("\nInvalid choice!!!!")

if __name__ == "__main__":
    main()
    mydp.close()