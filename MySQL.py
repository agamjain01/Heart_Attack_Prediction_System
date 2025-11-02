import mysql.connector
from tkinter import messagebox

def Save_Data_MySql(B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q):
    try:
        # Connect to MySQL
        mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="12345"
        )
        mycursor = mydb.cursor()
        print("Database Connected")
    except Exception as e:
        messagebox.showerror("Connection", f"Database Not Connected\n{e}")
        return
    
    try:
   
        mycursor.execute("CREATE DATABASE IF NOT EXISTS Heart_Disease_Prediction_System")
        mycursor.execute("USE Heart_Disease_Prediction_System")

        mycursor.execute("""
            CREATE TABLE IF NOT EXISTS Patient_Details(
                USER INT AUTO_INCREMENT PRIMARY KEY,
                Name VARCHAR(30),
                Date VARCHAR(30),
                DOB VARCHAR(30),
                age VARCHAR(10),
                sex VARCHAR(10),
                cp_type VARCHAR(10),
                trestbps VARCHAR(10),
                Chol VARCHAR(10),
                fbs VARCHAR(10),
                restecg VARCHAR(10),
                thalach VARCHAR(10),
                exang VARCHAR(10),
                Oldpeak VARCHAR(10),
                slope VARCHAR(10),
                thal VARCHAR(10),
                result VARCHAR(10)
            )
        """)

        insert_query = """
            INSERT INTO Patient_Details
            (Name, Date, DOB, age, sex, cp_type, trestbps, Chol, fbs, restecg, thalach, exang, Oldpeak, slope, thal, result)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
       
        values = (B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q)
        mycursor.execute(insert_query, values)

        mydb.commit()
        mydb.close()
        messagebox.showinfo("Save", "Data Saved Successfully")

    except :
        mycursor.execute("USE Heart_Disease_Prediction_System")
        mydb= mysql.connector.connect(
            host="localhost" ,user ="root", password="12345",database="Heart_Disease_Prediction_System"
        )
        
        mycursor = mydb.cursor()
        
        insert_query = """
            INSERT INTO Patient_Details
            (Name, Date, DOB, age, sex, cp_type, trestbps, Chol, fbs, restecg, thalach, exang, Oldpeak, slope, thal, result)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
       
        values = (B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q)
        mycursor.execute(insert_query, values)

        mydb.commit()
        mydb.close()
        messagebox.showinfo("Save", "Data Saved Successfully")
        
    


# Save_Data_MySql(
#     "Agarwal","2024-06-10","1990","34","1","0","130","250","0","1","187","0","3.5","1","2","1"
# )
