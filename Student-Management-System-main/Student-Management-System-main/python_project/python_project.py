import tkinter
from tkinter import ttk
import tkinter as tk
from tkcalendar import DateEntry
from tkinter import messagebox
import sqlite3


def enter_student_data():
    valid=True
    errors=[]
    name=full_name_entry.get()
    address=address_entry.get()
    birth_date=birth_entry.get()
    phone_number=phonenumber_entry.get()
    gender=gender_combobox.get()
    if not name or not address or not birth_date or not gender or not phone_number:
        valid=False
        errors.append("All fields are required.")
    for char in name:
        if not char.isalpha() and not char.isspace():
            valid=False
            errors.append("Name must contain only characters and spaces.")
            break
   
    for digit in phone_number:
            
            if not digit.isdigit():
                valid=False
                errors.append("Phone number must contain only numbers.")
                break
    if not valid:
        error_message = "\n".join(errors)
        tkinter.messagebox.showwarning("Error",error_message)
    else:
        conn=sqlite3.connect('Student data base.db')
        table_create_query='''CREATE TABLE IF NOT EXISTS "Student" (
        "ID"	INTEGER,
        "Full_Name"	TEXT NOT NULL,
        "Address"	TEXT NOT NULL,
        "Birth_Date"	TEXT NOT NULL,
        "Phone_number"	TEXT NOT NULL,
        "Gender"	TEXT NOT NULL,
        PRIMARY KEY("ID")
        )'''
        conn.execute(table_create_query)
        data_insert_query='''INSERT INTO Student (Full_Name, Address, Birth_Date, Phone_Number, Gender) 
        VALUES (?,?,?,?,?)'''
        data_insert_tuple=(name, address, birth_date, phone_number, gender)
        cursor=conn.cursor()
        cursor.execute(data_insert_query,data_insert_tuple)
        conn.commit()
        conn.close()
        tkinter.messagebox.showwarning("Success",f"Student '{name}' added successfully!")
    


def search_student():
    student_id = ID_entry.get().strip() 
    
    if not student_id:
        tkinter.messagebox.showwarning("Warning", "Please enter Student ID first!")
        return
    
    if not student_id.isdigit():
        tkinter.messagebox.showwarning("Warning", "ID must be a number!")
        return
    
    try:
        conn = sqlite3.connect('Student data base.db')
        cursor = conn.cursor()
        
        search_query = '''SELECT * FROM Student WHERE ID = ?'''
        cursor.execute(search_query, (student_id,))
        student = cursor.fetchone()  
        conn.close()
        
        if student:
            result_text = f"""            ID: {student[0]}
            Full Name: {student[1]}
            Address: {student[2]}
            Birth Date: {student[3]}
            Phone: {student[4]}
            Gender: {student[5]}"""
            result_box.config(text=result_text)
            
        else:
            result_box.config(text="") 
            tkinter.messagebox.showwarning("Not Found", "Student with this ID does not exist!")
            
    except sqlite3.Error as e:
        tkinter.messagebox.showerror("Database Error", f"Error: {e}")
    
def delete():
    student_id = ID_entry.get().strip()
    
    if not student_id:
        tkinter.messagebox.showwarning("Warning", "Please enter Student ID first!")
        return
    
    if not student_id.isdigit():
        tkinter.messagebox.showwarning("Warning", "ID must be a number!")
        return
    
    try:
        conn = sqlite3.connect('Student data base.db')
        cursor = conn.cursor()
        
        search_query = '''SELECT * FROM Student WHERE ID = ?'''
        cursor.execute(search_query, (student_id,))
        student = cursor.fetchone()
        
        if student:
            confirm = tkinter.messagebox.askyesno(
                "Confirm Delete",
                f"""Are you sure you want to delete this student?
 ID: {student[0]}
 Name: {student[1]}"""
            )
            
            if confirm:
                delete_query = '''DELETE FROM Student WHERE ID = ?'''
                cursor.execute(delete_query, (student_id,))
                conn.commit()
                
                result_box.config(text="")  
                tkinter.messagebox.showinfo("Success", f" Student with ID {student_id} deleted")
            else:
                tkinter.messagebox.showinfo("Cancelled", "Delete operation cancelled.")
        else:
            result_box.config(text="")
            tkinter.messagebox.showwarning("Not Found", "Student with this ID does not exist!")
        
        conn.close()
        
    except sqlite3.Error as e:
        tkinter.messagebox.showerror("Database Error", f"Error: {e}")

window = tkinter.Tk()
window.title("Data Entry Form")
window.geometry("750x580")


BG_COLOR = "#E8EAF6"          
FRAME_BG = "#F5F5FF"          
LABEL_FRAME_BG = "#EDE7F6"   
ENTRY_BG = "#FFFFFF"          
BTN_SEARCH_BG = "#5C6BC0"     
BTN_DELETE_BG = "#EF5350"     
BTN_SUBMIT_BG = "#66BB6A"     
BTN_HOVER = "#3949AB"         


window.configure(bg=BG_COLOR)

frame = tkinter.Frame(window, bg=BG_COLOR)
frame.pack(padx=20, pady=20)


student_info_frame = tkinter.LabelFrame(
    frame, 
    text="Student Information", 
    font=("Arial", 10, "bold"),
    bg=FRAME_BG,
    fg="#1A237E",              
    relief="groove",
    bd=2
)
student_info_frame.grid(row=0, column=0, padx=10, pady=(10, 15), sticky="ew")


full_name_label = tkinter.Label(
    student_info_frame, 
    text="Full Name", 
    font=("Arial", 9),
    bg=FRAME_BG,
    fg="#283593"
)
full_name_label.grid(row=0, column=0, padx=5, pady=(10, 0), sticky="w")
full_name_entry = tkinter.Entry(
    student_info_frame, 
    width=18, 
    font=("Arial", 9),
    bg=ENTRY_BG,
    relief="solid",
    bd=1
)
full_name_entry.grid(row=1, column=0, padx=5, pady=(0, 8))

address_label = tkinter.Label(
    student_info_frame, 
    text="Address", 
    font=("Arial", 9),
    bg=FRAME_BG,
    fg="#283593"
)
address_label.grid(row=0, column=1, padx=5, pady=(10, 0), sticky="w")
address_entry = tkinter.Entry(
    student_info_frame, 
    width=18, 
    font=("Arial", 9),
    bg=ENTRY_BG,
    relief="solid",
    bd=1
)
address_entry.grid(row=1, column=1, padx=5, pady=(0, 8))

birth_label = tk.Label(
    student_info_frame, 
    text="Birth Date", 
    font=("Arial", 9),
    bg=FRAME_BG,
    fg="#283593"
)
birth_label.grid(row=0, column=2, padx=5, pady=(10, 0), sticky="w")
birth_entry = DateEntry(
    student_info_frame, 
    date_pattern='yyyy-mm-dd', 
    width=15,
    bg=ENTRY_BG,
    foreground="#1A237E"
)
birth_entry.grid(row=1, column=2, padx=5, pady=(0, 8))


phonenumber_label = tkinter.Label(
    student_info_frame, 
    text="Phone Number", 
    font=("Arial", 9),
    bg=FRAME_BG,
    fg="#283593"
)
phonenumber_label.grid(row=2, column=0, padx=5, pady=(5, 0), sticky="w")
phonenumber_entry = tkinter.Entry(
    student_info_frame, 
    width=18, 
    font=("Arial", 9),
    bg=ENTRY_BG,
    relief="solid",
    bd=1
)
phonenumber_entry.grid(row=3, column=0, padx=5, pady=(0, 8))

gender_label = tkinter.Label(
    student_info_frame, 
    text="Gender", 
    font=("Arial", 9),
    bg=FRAME_BG,
    fg="#283593"
)
gender_label.grid(row=2, column=1, padx=5, pady=(5, 0), sticky="w")
gender_combobox = ttk.Combobox(
    student_info_frame, 
    values=["Male", "Female"], 
    width=16,
    font=("Arial", 9)
)
gender_combobox.grid(row=3, column=1, padx=5, pady=(0, 8))


submit = tkinter.Button(
    student_info_frame, 
    text="Submit", 
    bg=BTN_SUBMIT_BG, 
    fg="white", 
    font=("Arial", 9, "bold"), 
    width=12, 
    cursor="hand2",
    relief="raised",
    bd=2,
    activebackground="#43A047",
    activeforeground="white",
    command=enter_student_data
)
submit.grid(row=4, column=0, columnspan=3, pady=(10, 15))


student_delete_search_frame = tkinter.LabelFrame(
    frame, 
    text="Search & Delete", 
    font=("Arial", 10, "bold"),
    bg=FRAME_BG,
    fg="#1A237E",
    relief="groove",
    bd=2
)
student_delete_search_frame.grid(row=1, column=0, padx=10, pady=(10, 15), sticky="ew")

ID_label = tkinter.Label(
    student_delete_search_frame, 
    text="Enter Student ID", 
    font=("Arial", 9),
    bg=FRAME_BG,
    fg="#283593"
)
ID_label.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="w")
ID_entry = tkinter.Entry(
    student_delete_search_frame, 
    width=25, 
    font=("Arial", 9),
    bg=ENTRY_BG,
    relief="solid",
    bd=1
)
ID_entry.grid(row=1, column=0, padx=10, pady=(0, 10))


button_frame = tkinter.Frame(student_delete_search_frame, bg=FRAME_BG)
button_frame.grid(row=2, column=0, pady=(5, 5))

search_btn = tkinter.Button(
    button_frame, 
    text="Search", 
    bg=BTN_SEARCH_BG, 
    fg="white",
    font=("Arial", 9, "bold"), 
    width=12, 
    cursor="hand2",
    relief="raised",
    bd=2,
    activebackground="#3F51B5",
    activeforeground="white",
    command=search_student
)
search_btn.grid(row=0, column=0, padx=(0, 10), pady=5)

delete_btn = tkinter.Button(
    button_frame, 
    text="Delete", 
    bg=BTN_DELETE_BG, 
    fg="white",
    font=("Arial", 9, "bold"), 
    width=12, 
    cursor="hand2",
    relief="raised",
    bd=2,
    activebackground="#D32F2F",
    activeforeground="white",
    command=delete
)
delete_btn.grid(row=0, column=1, padx=(10, 0), pady=5)


result_label = tk.Label(
    student_delete_search_frame, 
    text="Student Data Preview", 
    font=("Arial", 9, "bold"),
    bg=FRAME_BG,
    fg="#1A237E"
)
result_label.grid(row=3, column=0, padx=10, pady=(15, 0), sticky="w")

result_box = tk.Label(
    student_delete_search_frame, 
    text="", 
    relief="sunken", 
    background="#FAFAFA",     
    width=45, 
    height=6, 
    anchor="nw", 
    justify="left", 
    font=("Arial", 9),
    bd=2
)
result_box.grid(row=4, column=0, padx=10, pady=(5, 15))

window.mainloop()