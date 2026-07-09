from tkinter import *
from tkinter import messagebox
accounts = []

def login_button():
    username = userEntry.get()
    password = passEntry.get()
    with open("accounts.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            account = {"username":data[0], "password":data[1]}
            accounts.append(account)
        found = False
        while not found:
            for acc in accounts:
                if username == acc["username"] and password == acc["password"]:
                    messagebox.showinfo("Login", "Login successful!")
                    found = True
                    window.destroy()
                    import sis
                    sis.main()
            if not found:
                messagebox.showerror("Error", "Login unsuccessful.")
                return

def register_button():
    username = userEntry.get()
    password = passEntry.get()
    if username == "" or password == "":
        messagebox.showwarning("Warning", "The form must be completed!")
        return
    userEntry.delete(0,END)
    passEntry.delete(0,END)
    with open("accounts.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            #account = {"username":data[0], "password":data[1]}
            if username == data[0]:
                messagebox.showerror("Error", "You can't register the same profile!")
                return
    with open("accounts.txt", "a") as f:
        f.write(f"{username},{password}\n")

    messagebox.showinfo("Registration", "Account registered successfully!")

def main():
    #Main window
    global userEntry, passEntry, window
    window = Tk()
    window.title("Student Information System")
    window.geometry("400x400")
    window.resizable(False, False)
    window.config(bg="#D6C4C4")
    icon = PhotoImage(file='images/11284777.png')
    window.iconphoto(True,icon)

    #Title
    titleFrame = Frame(window, bg="#D6C4C4", pady=10)
    titleFrame.pack(fill="x")
    titleLabel = Label(titleFrame, text="Student Information System", font=("Arial", 15, "bold"), bg="#E24A4A", fg="white",pady=10,padx=50)
    titleLabel.pack(pady=25)

    #Input
    formFrame = Frame(window, padx=20, pady=20, bg="#D6C4C4")
    formFrame.pack(pady=10)

    '''Labels and Entry Widgets'''
    Label(formFrame, text="Username:", font=("Arial", 15), bg="#D6C4C4").grid(row=0, column=0, sticky="w")
    userEntry = Entry(formFrame, width=20,font=("Arial", 15))
    userEntry.grid(row=0, column=1, pady=5)
    Label(formFrame, text="Password:", font=("Arial", 15), bg="#D6C4C4").grid(row=1, column=0, sticky="w")
    passEntry = Entry(formFrame, width=20,font=("Arial", 15), show="*")
    passEntry.grid(row=1, column=1, pady=5)

    #Button
    buttonFrame = Frame(window, pady=10, bg="#D6C4C4")
    buttonFrame.pack()
    submitButton = Button(buttonFrame, text="Login", bg="green", fg="white", width=10, font=("Arial", 15), command=login_button)
    submitButton.grid(row=0, column=0, padx=5)
    registerButton = Button(buttonFrame, text="Register", bg="orange", fg="white", width=10, font=("Arial", 15), command=register_button)
    registerButton.grid(row=0, column=1, padx=5)

    window.mainloop()

#main()