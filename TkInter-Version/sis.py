from tkinter import *
from tkinter import messagebox
from tkinter import ttk

#students = []
student_id = []
with open("students.txt", "r") as f:
    for line in f:
        data = line.strip().split(",")
        data[0] = int(data[0])
        student_id.append(data[0])
'''for id in student_id:
    print(id)'''

def item_select(_):
    idEntry.delete(0,END)
    fnameEntry.delete(0,END)
    mnameEntry.delete(0,END)
    lnameEntry.delete(0,END)
    courseEntry.delete(0,END)
    yearEntry.delete(0,END)
    ye = None
    for i in table.selection():
        ye = (table.item(i)['values'])
    if ye:  
        idEntry.insert(0, ye[0])
        fnameEntry.insert(0, ye[1])
        mnameEntry.insert(0, ye[2])
        lnameEntry.insert(0, ye[3])
        courseEntry.insert(0, ye[4])
        yearEntry.insert(0, ye[5])

def submit():
    sid = idEntry.get().strip()
    if sid == "":
        sid = 2025000000
        for id in student_id:
            if id >= sid:
                sid = id + 1
        student_id.append(sid)
        idEntry.insert(0,sid)
    fname = fnameEntry.get().strip()
    mname = mnameEntry.get().strip()
    lname = lnameEntry.get().strip()
    course = courseEntry.get().strip()
    year = yearEntry.get().strip()

    if fname == "" or mname == "" or lname == "" or course == "" or year == "":
        messagebox.showerror("Error", "Student information can't be blank!")
        return
    if not str(sid).isdigit():
        messagebox.showerror("Error", "Student ID number must be digits!")
        return
    if len(year) > 1:
            messagebox.showerror("Error", "Student year must be a one digit!")
            return
    if not year.isdigit():
        messagebox.showerror("Error", "Student year must be a digit!")
        return
    for row in table.get_children():
        if sid == table.set(row, 'idnum'):
            messagebox.showerror("Error", "You can't use the same ID number!")
            return
        
    with open("students.txt", "a") as f:
        f.write(f"{sid},{fname},{mname},{lname},{course},{year}\n")

    messagebox.showinfo("Successful", "Student is enrolled!")
    student = [sid, fname, mname, lname, course, year]
    table.insert(parent='',index=0,values=student)
    clear()

def update():
    if messagebox.askokcancel("Warning", "You are about to update a student."):
        sid = idEntry.get().strip()
        fname = fnameEntry.get().strip()
        mname = mnameEntry.get().strip()
        lname = lnameEntry.get().strip()
        course = courseEntry.get().strip()
        year = yearEntry.get().strip()

        if sid == "" or fname == "" or mname == "" or lname == "" or course == "" or year == "":
            messagebox.showerror("Error", "Student information can't blank!")
            return
        if not sid.isdigit():
            messagebox.showerror("Error", "Student ID number must be digits!")
            return
        if not year.isdigit():
            messagebox.showerror("Error", "Student year must be a digit!")
            return
        if not len(year) > 0:
            messagebox.showerror("Error", "Student year must be a one digit!")
            return
        for i in table.selection():
            student_id = table.item(i)['values'][0]
            if sid != str(student_id):
                messagebox.showerror("Error", "Student ID number can't be changed!")
                return
            with open("students.txt", "r") as f:
                lines = f.readlines()
            with open("students.txt", "w") as f:
                for line in lines:
                    data = line.strip().split(",")
                    if data[0] != str(student_id):
                        f.write(line)
                f.write(f"{sid},{fname},{mname},{lname},{course},{year}\n")
            student = [sid, fname, mname, lname, course, year]
            table.delete(i)
            table.insert(parent='',index=0,values=student)
            messagebox.showinfo("Update","Student information has bee updated.")
    clear()

def clear():
    idEntry.delete(0,END)
    fnameEntry.delete(0,END)
    mnameEntry.delete(0,END)
    lnameEntry.delete(0,END)
    yearEntry.delete(0,END)
    courseEntry.delete(0,END)
    for i in table.selection():
        table.selection_remove(i)

def delete():
    if messagebox.askokcancel("Warning", "You are about to delete a student!"):
        for i in table.selection():
            student_id = table.item(i)['values'][0]
            with open("students.txt", "r") as f:
                lines = f.readlines()
            with open("students.txt", "w") as f:
                for line in lines:
                    data = line.strip().split(",")
                    if data[0] != str(student_id):
                        f.write(line)
            table.delete(i)
        messagebox.showinfo("Deleted", "Student information has been deleted.")

def logout():
    if messagebox.askokcancel("Warning", "You're about to logout of the system, are you sure?"):
        window.destroy()

def main():
    global idEntry, fnameEntry, mnameEntry, lnameEntry, yearEntry, courseEntry, table, window

    window = Tk()
    window.title("Student Information System")
    window.geometry("1280x720")
    window.config(bg="#D6C4C4")
    icon = PhotoImage(file='images/5435129.png')

    titleLabel = Label(window, text="Student Information System", font=("Arial", 20), bg="#D6C4C4")
    titleLabel.pack(pady=25)

    #Table
    table = ttk.Treeview(window, columns=('idnum','fname','mname','lname','course','year'), show='headings')
    table.heading('idnum', text='ID Number')
    table.column('idnum', anchor=CENTER)
    table.heading('fname', text='First Name')
    table.column('fname', anchor=CENTER)
    table.heading('mname', text='Middle Name')
    table.column('mname', anchor=CENTER)
    table.heading('lname', text='Last Name')
    table.column('lname', anchor=CENTER)
    table.heading('course', text='Course')
    table.column('course', anchor=CENTER)
    table.heading('year', text='Year')
    table.column('year', anchor=CENTER)
    table.pack(fill='both',expand=True,padx=10,pady=10)

    table.bind('<<TreeviewSelect>>', item_select)

    with open("students.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            #student = {"id":data[0],"name":data[1],"year":data[2],"course":data[3]}
            student = [data[0],data[1],data[2],data[3],data[4],data[5]]
            #students.append(student)
            
            table.insert(parent='',index=0,values=student)
    #print(students) # idk just for testing purposes
    
    #Information input
    infoFrame = Frame(window, padx=20, pady=20, bg="#D6C4C4")
    infoFrame.pack()

    Label(infoFrame, text="ID Number:", font=("Arial", 20), bg="#D6C4C4").grid(row=0, column=0, sticky="w")
    idEntry = Entry(infoFrame, width=20,font=("Arial", 20))
    idEntry.grid(row=0, column=1, pady=5, sticky="w")

    Label(infoFrame, text="First Name:", font=("Arial", 20), bg="#D6C4C4").grid(row=1, column=0, sticky="w")
    fnameEntry = Entry(infoFrame, width=20,font=("Arial", 20))
    fnameEntry.grid(row=1, column=1, pady=5, sticky="w")

    Label(infoFrame, text="Middle Name:", font=("Arial", 20), bg="#D6C4C4").grid(row=2, column=0, sticky="w")
    mnameEntry = Entry(infoFrame, width=20,font=("Arial", 20))
    mnameEntry.grid(row=2, column=1, pady=5, sticky="w")

    Label(infoFrame, text="Last Name:", font=("Arial", 20), bg="#D6C4C4").grid(row=3, column=0, sticky="w")
    lnameEntry = Entry(infoFrame, width=20,font=("Arial", 20))
    lnameEntry.grid(row=3, column=1, pady=5, sticky="w")

    Label(infoFrame, text="Course:", font=("Arial", 20), bg="#D6C4C4").grid(row=4, column=0, sticky="w")
    courseEntry = ttk.Combobox(infoFrame, width=19, font=("Arial", 20))
    courseEntry['values'] = ("BSCE", "BSGE", "BSCpE", "BSIT")
    courseEntry.grid(row=4, column=1, pady=5, sticky="w")

    Label(infoFrame, text="Year:", font=("Arial", 20), bg="#D6C4C4").grid(row=5, column=0, sticky="w")
    yearEntry = ttk.Combobox(infoFrame, width=19,font=("Arial", 20))
    yearEntry['values'] = (1, 2, 3, 4)
    yearEntry.grid(row=5, column=1, pady=5, sticky="w")

    #Buttons
    buttonFrame = Frame(window, padx=20, pady=20, bg="#D6C4C4")
    buttonFrame.pack()
    Button(buttonFrame, text="Submit", bg="green", fg="white", width=8, font=("Arial", 15), command=submit).grid(row=4, column=0, sticky="w")
    Button(buttonFrame, text="Update", bg="yellow", fg="black", width=8, font=("Arial", 15), command=update).grid(row=4, column=1, sticky="w",padx=10)
    Button(buttonFrame, text="Clear", bg="orange", fg="white", width=8, font=("Arial", 15), command=clear).grid(row=4, column=2, sticky="w")
    Button(buttonFrame, text="Delete", bg="red", fg="white", width=8, font=("Arial", 15), command=delete).grid(row=4, column=3, sticky="w",padx=10)
    Button(buttonFrame, text="Logout", bg="blue", fg="white", width=8, font=("Arial", 15), command=logout).grid(row=4, column=4, sticky="w")

    window.mainloop()

#main()