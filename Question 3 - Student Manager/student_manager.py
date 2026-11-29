# imports the tkinter and pillow module with tkinter's message box and ttk
# json is also imported in order to load the student data used in the table
from tkinter import *
from tkinter import  messagebox, ttk
from PIL import ImageTk, Image
import json 

# ====== Sets up the output window ======
root = Tk()

# Changes the root window title, size, icon, and background
root.geometry("1000x600")
root.title("Student Manager")
root.resizable(0,0) # Makes the user unable to change the window size
root.iconbitmap("Question 3 - Student Manager/flower.ico")
root.configure(bg="white")

# ====== Loads the student data ======
with open("Question 3 - Student Manager/students.json", "r") as file:
    data = json.load(file)

students = data["Student Details : "]

selected_student = None

# ====== Function for calculating the results ======
def calculate(student):
    coursework = (student["Course1_marks"]+ student["Course2_marks"]+ student["Course3_marks"])

    overall = coursework + student["Exam_marks"]

    percentage = (overall / 160) * 100

    # Gives a grade based on the percentage of marks
    if percentage >= 70:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else: 
        grade = "F"

    return coursework, overall, percentage, grade

# ====== Saves the added data ======
def save():
    data["Student Details : "] = students

    with open ("Question 3 - Student Manager/students.json", "w") as file:
        json.dump(data, file, indent=4)

    # Section for updating the txt file
    with open ("Question 3 - Student Manager/studentMarks.txt", "w") as file:
        file.write(str(len(students)) + "\n")

        for student in students:
            file.write(f"{student["student_id"]},"
                       f"{student["student_name"]},"
                       f"{student["Course1_marks"]},"
                       f"{student["Course2_marks"]},"
                       f"{student["Course3_marks"]},"
                       f"{student["Exam_marks"]}\n")

# ====== Function that displays the students records in the table ======
def display(student_list):

    global selected_student

    selected_student = None

    # Clears the previous contents of the table
    for widget in table.winfo_children():
        widget.destroy()

    headings = [
        "Student ID",
        "Student Name",
        "Total Coursework",
        "Exam",
        "Overall",
        "Percentage",
        "Grade"
    ]

    # Creates the headings for the table
    for column, heading in enumerate(headings):
        Label(table, text=heading, 
              bg="#381212", fg="white",
              font=("Arial", 10, "bold"),
              pady=12).grid(row=0, column=column, 
                            sticky="nsew", padx=2, pady=2)

    # Displays the student records in the table
    for row, student in enumerate(student_list, start=1):
        coursework, overall, percentage, grade = calculate(student)

        values = [
            student["student_id"],
            student["student_name"],
            coursework,
            student["Exam_marks"],
            overall,
            f"{percentage:.2f}%",
            grade
        ]

        for column, value in enumerate(values):
            cell = Label(table, text=value, 
                       bg="white", fg="#381212", 
                       font=("Arial",9), pady=10, 
                       relief="solid", borderwidth=1)

            cell.grid(row=row, column=column, 
                      sticky ="nsew", padx=2, pady=2)

            cell.bind("<Button-1>", lambda event, sid=student["student_id"]:select_student(sid))

    # Updates the class summary 
    if len(students) > 0:   
        total_percentage = sum(calculate(student)[2] for student in students)
        # didvides the total percentage with the number of students
        average = total_percentage / len(students)

        summary.config(text=f"Total number of students: {len(students)} \n" f"Class Average: {average:.2f}%")
   
    else:
        summary.config(text="No student records available")

# ====== Function which finds the student by their name or ID ======
def find(search):
    search = search.strip().lower()

    for student in students:
        if (str(student["student_id"]) == search or student["student_name"].lower() == search):

            return student

    return None

# ====== Function for Student Selection ======
def select_student(student_id):
    global selected_student

    selected_student = student_id
    student = find(str(student_id))

    if student:
        status.config(text = f"Showing selected student: {student["student_name"]}")

# ====== Function for searching for a atudent ======
def search_student():
    search = search_entry.get()

    if search.strip() == "":
        messagebox.showwarning("Warning", "Please enter a student name or ID")
        return

    student = find(search)

    if student:
        display([student])
        status.config(text=f"Showing record of student: {student["student_name"]}")
    else:
        messagebox.showinfo("Not Found", "Student record could not be found")

# ====== Function for viewing all students ======
def view_all():
    display(students)

    status.config(text="All Student Records Shown")

# ====== Function to show the highest mark ======
def highest_marks():

    highest = max(students, key=lambda student: calculate(student)[1])
    display([highest])

    status.config(text="Showing student with the highest marks")

# ====== Function to show the lowest mark ======
def lowest_marks():

    lowest = min(students, key=lambda student: calculate(student)[1])
    display([lowest])

    status.config(text="Showing student with the lowest marks")

# ====== Function for sorting the student records using different columns ======
def sort(column, order):
    if column == "Student ID":
        sorted_students = sorted(students, 
                                key=lambda student: student["student_id"], 
                                reverse=(order =="Descending"))
    elif column == "Student Name":
        sorted_students = sorted(students, 
                                key=lambda student: student["student_name"].lower(), 
                                reverse=(order =="Descending"))
    elif column == "Total Coursework Marks":
            sorted_students = sorted(students, 
                                    key=lambda student: calculate(student)[0], 
                                    reverse=(order =="Descending"))
    elif column == "Exam Marks":
            sorted_students = sorted(students, 
                                    key=lambda student: student["Exam_marks"], 
                                    reverse=(order =="Descending"))
    elif column == "Overall Marks":
            sorted_students = sorted(students, 
                                    key=lambda student: calculate(student)[1], 
                                    reverse=(order =="Descending"))
    display(sorted_students)

# ====== Window for student sorting ======
def open_sort():

    # Changes the soting window title, size, icon, and background
    sort_window = Toplevel(root)
    sort_window.title("Sort Student Records")
    sort_window.geometry("300x300")
    sort_window.resizable(0,0)
    sort_window.configure(bg="#D8D0CC")
    sort_window.iconbitmap("Question 3 - Student Manager/flower.ico")

    # Label for the Sorting window
    sort_title = Label(sort_window, text="Sort Student's records",
                       font=("Georgia", 14, "bold"),
                       bg="#D8D0CC", fg="#5A2929")
    sort_title.pack(pady=(20, 25))

    # ====== Selection of column to be sorted ======
    select1 = Label(sort_window, text="Please select a column to sort",
                           font=("Arial", 11, "bold"),
                           bg="#D8D0CC", fg="#5A2929")
    select1.pack(pady=5)

    # The dropdown menu for the column sorting choice
    choice1 = ttk.Combobox(sort_window, 
                           values=["Student ID", "Student Name", 
                                   "Total Coursework Marks", 
                                   "Exam Marks", "Overall Marks"], 
                                   state= "readonly", width=28)
    choice1.pack()
    # Sets the "Student ID" option as the default value in the dropdown menu
    choice1.set("Student ID")

    # ====== Selection of sorting order ======
    select2 = Label(sort_window, text="Please select a sorting order",
                           font=("Arial", 11, "bold"),
                           bg="#D8D0CC", fg="#5A2929")
    select2.pack(pady=5)

    # The dropdown menu for the column sorting choice
    choice2 = ttk.Combobox(sort_window, 
                               values=["Ascending", "Descending"], 
                                       state= "readonly", width=28)
    choice2.pack()
    # Sets the "Ascending" option as the default value in the dropdown menu
    choice2.set("Ascending")
    
    # ====== Function for getting user's selection for sorting ======
    def get_choice():
        column = choice1.get()
        order = choice2.get()

        # Messagebox for the confirmation of sorting conditions
        confirm = messagebox.askyesno("Confirm Sorting Conditions", 
                                      f"Would you like to sort the {column} column"
                                      f" in {order} order?")

        if confirm:
            sort(column, order)

            # Displays the sorting conditions is the status label
            status.config(text= f"Records sorted by the {column} column in {order} order")

            sort_window.destroy()

    # Button to finalise sorting conditions  
    select_choices = Button(sort_window, text="Sort", 
              font=("Times New Roman", 12, "bold"), 
              bg="#5A2929", fg="white", 
              activebackground="#7A4444", 
              activeforeground="white", 
              relief="flat", width=20,
              command=get_choice)
    select_choices.pack(pady=10)  

# ====== Function for getting the selected student record ======
def get_selected_student():
    if selected_student is not None:
        for student in students:
            if student["student_id"] == selected_student:
                return student
    return find(search_entry.get())

# ====== Form for adding or updating a student's record ======
def student_form(existing_student=None):
    form = Toplevel(root)

    if existing_student:
        form.title("Update Student Record")
    else:
        form.title("Add Student Record")

    form.geometry("500x500")
    form.resizable(0,0)
    form.configure(bg="#D8D0CC")
    form.iconbitmap("Question 3 - Student Manager/flower.ico")

    form_title_text = "Update Student Record" if existing_student else "Add Student Record"

    form_title = Label(form, text= form_title_text,
                       font=("Georgia", 14, "bold"),
                       bg="#D8D0CC", fg="#5A2929")
    form_title.pack(pady=15)

    # ====== Labels and entry for each field required ======
    # Label and Entry for the Student ID
    Label(form, text="Student ID", 
          font=("Arial", 12, "bold"), 
          bg="#D8D0CC", fg="#5A2929").pack(pady=5)
    
    student_id_entry = Entry(form, width=30, 
                             relief= "solid", 
                             font=("Arial", 11))
    student_id_entry.pack(pady= 2)

    # Label and Entry for the Student Name
    Label(form, text="Student Name", 
              font=("Arial", 12, "bold"), 
              bg="#D8D0CC", fg="#5A2929").pack(pady=5)
        
    student_name_entry = Entry(form, width=30, 
                                 relief= "solid", 
                                 font=("Arial", 11))
    student_name_entry.pack(pady= 2)

    # Label and Entry for the Course 1 Marks
    Label(form, text="Course 1 Marks", 
              font=("Arial", 12, "bold"), 
              bg="#D8D0CC", fg="#5A2929").pack(pady=5)
        
    course1_entry = Entry(form, width=30, 
                                 relief= "solid", 
                                 font=("Arial", 11))
    course1_entry.pack(pady= 2)

    # Label and Entry for the Course 2 Marks
    Label(form, text="Course 2 Marks", 
              font=("Arial", 12, "bold"), 
              bg="#D8D0CC", fg="#5A2929").pack(pady=5)
        
    course2_entry = Entry(form, width=30, 
                                 relief= "solid", 
                                 font=("Arial", 11))
    course2_entry.pack(pady= 2)

    # Label and Entry for the Course 3 Marks
    Label(form, text="Course 3 Marks", 
              font=("Arial", 12, "bold"), 
              bg="#D8D0CC", fg="#5A2929").pack(pady=5)
        
    course3_entry = Entry(form, width=30, 
                                 relief= "solid", 
                                 font=("Arial", 11))
    course3_entry.pack(pady= 2)

    # Label and Entry for the Exam Marks
    Label(form, text="Exam Marks", 
              font=("Arial", 12, "bold"), 
              bg="#D8D0CC", fg="#5A2929").pack(pady=5)
        
    exam_entry = Entry(form, width=30, 
                                 relief= "solid", 
                                 font=("Arial", 11))
    exam_entry.pack(pady= 2)

    if existing_student:
        student_id_entry.insert(0, str(existing_student["student_id"]))
        student_name_entry.insert(0, existing_student["student_name"])
        course1_entry.insert(0, str(existing_student["Course1_marks"]))
        course2_entry.insert(0, str(existing_student["Course2_marks"]))
        course3_entry.insert(0, str(existing_student["Course3_marks"]))
        exam_entry.insert(0, str(existing_student["Exam_marks"]))

    # ====== Function for saving the student information ======
    def save_student():

        try:
            student_id = int(student_id_entry.get())
            student_name = student_name_entry.get().strip()
            course1 = int(course1_entry.get())
            course2 = int(course2_entry.get())
            course3 = int(course3_entry.get())
            exam = int(exam_entry.get())

            # Checks if the student name field is empty
            if student_name == "":
                messagebox.showwarning("Invalid Input", "Please enter a student name.")
                return

            # Checks if the course marks are between 0 and 20
            if not (0 <= course1 <= 20 and 0 <= course2 <= 20 and 0 <= course3 <= 20):
                messagebox.showwarning("Invalid Marks", "Please enter marks between 0 and 20.")
                return

            # Checks if the course marks are between 0 and 100
            if not (0 <= exam <= 100):
                messagebox.showwarning("Invalid Marks", "Please enter marks between 0 and 100.")
                return

            # Checks if the student ID is already being used by another student
            for student in students:
                if student["student_id"] == student_id:
                    if student != existing_student:
                        messagebox.showwarning("Duplicate ID", "This student ID is already in use.")
                        return

            # Checks for negative entry for the student ID
            if student_id <=0:
                messagebox.showwarning("Invalid Student ID", "Please enter a positive Student ID")
                return

            # Stores the new student's records
            new_student = {
                "student_id": student_id,
                "student_name": student_name,
                "Course1_marks": course1,
                "Course2_marks": course2,
                "Course3_marks": course3,
                "Exam_marks": exam
            }

            # Updates an existing student's record
            if existing_student:
                index = students.index(existing_student)
                students[index] = new_student

                messagebox.showinfo("Update Success", "Student record updated.")

            # Adds a new student
            else:

                students.append(new_student)
                messagebox.showinfo("Adding Success", "Student record added successfully")

            save()
            view_all()
            form.destroy()

        except ValueError:
          messagebox.showerror("Invalid Input", 
                               "Please enter valid numbers for the ID and Marks")

      # ====== Button for saving the record ======
    Button(form, text="Save", 
               font=("Times New Roman", 12, "bold"), 
               bg="#5A2929", fg="white", 
               activebackground="#7A4444", 
               activeforeground="white", 
               relief="flat", width=26,
               command= save_student).pack(pady=15)

# ====== Function for adding a student ======
def add_student():
      student_form()

# ====== Function for updating a student record ======
def update_student():
      student = get_selected_student()

      if student:
          student_form(student)

      else:
          messagebox.showinfo("Student not found", "Please select a student from the table or use the search bar.")

# ====== Function for deleting a student record ======
def delete_student():
    student = get_selected_student()

    # Adds a messagebox for the confirmation of the deletion of the record
    if student:
        confirm = messagebox.askyesno("Confirm deletion", f"Are you sure you want to delete {student["student_name"]}'s record?")

        if confirm:
            students.remove(student)

            save()
            view_all()

            messagebox.showinfo("Deletion Success", "Student deleted successfully.")

    else:
        messagebox.showinfo("Student not found", "Please select a student from the table or use the search bar.")

# ====== Design for the GUI ======
# ====== Header Design ======
header = Frame(root, bg="#381212")
# Adds an image to the header frame of the root window
bg1 = Image.open("Question 3 - Student Manager/books.jpg") 
bg2 = bg1.resize((80,80)) 
img2 = ImageTk.PhotoImage(bg2)
imgLabel2 = Label(header, image=img2, bg="#381212")
imgLabel2.place(x=-2,y=-2)

header_title = Label(header, text="Student Manager", 
                     font=("Georgia", 16, "bold"), 
                     bg="#381212", fg="white")
header_title.place(x=90, y=25)

header.place(x=0, y=0, height=80, width=1000)

# ====== Sidebar Design ======
# Sidebar frame for the buttons in the program
sidebar = Frame(root, bg="lightgray")
sidebar.place(x=10, y=90, height=500, width=200)

# Separation for the student manager
Label(sidebar, text="View Records: ", 
      font=("Times New Roman", 14, "bold"), 
      bg="lightgray", fg="#5A2929").pack(pady=(30, 5))

# Button with the command to show all the records in the original order
view = Button(sidebar, text="View All Records", 
              font=("Times New Roman", 11, "bold"), 
              bg="#5A2929", fg="white", 
              activebackground="#7A4444", 
              activeforeground="white", 
              relief="flat", width=17,
              command=view_all)
view.pack(pady=(10,5))

# Button to show the student record with the highest marks
highest = Button(sidebar, text="Highest Marks", 
                 font=("Times New Roman", 11, "bold"), 
                 bg="#5A2929", fg="white", 
                 activebackground="#7A4444", 
                 activeforeground="white", 
                 relief="flat", width=17,
                 command= highest_marks)
highest.pack(pady=5)

# Button to show the student record with the lowest marks
lowest = Button(sidebar, text="Lowest Marks", 
                font=("Times New Roman", 11, "bold"), 
                bg="#5A2929", fg="white", 
                activebackground="#7A4444", 
                activeforeground="white", 
                relief="flat", width=17,
                command=lowest_marks)
lowest.pack(pady=5)

# Separation for the student manager
Label(sidebar, text="Manage Records: ", 
      font=("Times New Roman", 14, "bold"), 
      bg="lightgray", fg="#5A2929").pack(pady=10)

# Button for sorting the student records, opening a separate window for the user
sorting = Button(sidebar, text="Sort Students", 
                   font=("Times New Roman", 11, "bold"), 
                   bg="#5A2929", fg="white", 
                   activebackground="#7A4444", 
                   activeforeground="white", 
                   relief="flat", width=17,
                   command=open_sort)
sorting.pack(pady=(10,5))

# Button for adding a new student record
add = Button(sidebar, text="Add Student", 
             font=("Times New Roman", 11, "bold"), 
             bg="#5A2929", fg="white", 
             activebackground="#7A4444", 
             activeforeground="white", 
             relief="flat", width=17,
             command= add_student)
add.pack(pady=5)

# Button for updating an existing student's record
update = Button(sidebar, text="Update Student", 
                font=("Times New Roman", 11, "bold"), 
                bg="#5A2929", fg="white", 
                activebackground="#7A4444", 
                activeforeground="white", 
                relief="flat", width=17, 
                command= update_student)
update.pack(pady=5)

# Button for deleting a student record
delete = Button(sidebar, text="Delete Student", 
                font=("Times New Roman", 11, "bold"), 
                bg="#5A2929", fg="white", 
                activebackground="#7A4444", 
                activeforeground="white", 
                relief="flat", width=17,
                command= delete_student)
delete.pack(pady=5)

# ====== Main Section ======
main_sec = Frame(root, bg="white")
main_sec.place(x=220, y=90, width=770, height=500)

main_title = Label(main_sec, text="Student Records", 
                   font=("Georgia", 20, "bold"), 
                   bg="white", fg="#5A2929" )
main_title.pack(anchor="w", pady=5)

# Entry section for the user
search_entry = Entry(main_sec, 
                     font=("Arial", 11), 
                     width=30, relief="solid")
search_entry.pack(anchor="w", pady=5)

# Button for searching for a student record
search_button = Button(main_sec, text="Search", 
                       font=("Arial", 10), 
                       bg="#5A2929", fg="white", 
                       activebackground="#7A4444", 
                       activeforeground="white", 
                       width=10,
                       command=search_student)
search_button.place(x=250, y= 45)

# Label for the table status
status = Label(main_sec,text="No records currently shown", 
                font=("Georgia", 12, "bold"), 
                bg="white", fg="#7A4444")
status.pack(anchor= "w", pady= 5)

# ====== Table Section ======
# Frame for containing the main table of student records and the scroll bar
table_box= Frame(main_sec, width=750, height= 300, bg="lightgray", relief="solid", borderwidth=1)
table_box.place(x=0, y=125)

# Makes sure the frame does not resize
table_box.pack_propagate(False)

# Canvas for the table
table_canvas = Canvas(table_box, bg="lightgray", 
                      highlightthickness=0)
table_canvas.pack(side=LEFT, fill=BOTH, expand=True)

# Makes sure the table fits the canvas' width
def resize(event):
    table_canvas.itemconfig(window, width=event.width)

# ====== The table frame in the canvas ======
table = Frame(table_canvas, bg="lightgray")

window = table_canvas.create_window((0,0), window=table, anchor="nw")

# Configures the columns to use the window width equally
for column in range(7):
    table.grid_columnconfigure(column, weight=1)

# Scroll bar for the student records
scroll = Scrollbar(table_box, orient=VERTICAL, command=table_canvas.yview)
scroll.pack(side=RIGHT, fill=Y)

# Connects the scrollbar to the canvas
table_canvas.config(yscrollcommand=scroll.set)

# Updates the scrollable table when the size of it changes
def update_scroll(event):
    table_canvas.config(scrollregion=table_canvas.bbox("all"))

table.bind("<Configure>", update_scroll)

table_canvas.bind("<Configure>", resize)

# ====== Summary of the class records ======
summary = Label(main_sec, text="", 
                font=("Georgia", 12, "bold"), 
                bg="white", fg="#5A2929", justify= "left" )

summary.place(x=0, y=430)

# Runs the application
root.mainloop()
