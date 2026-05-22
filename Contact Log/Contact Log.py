import tkinter as tk
from tkinter import messagebox


class MyGUI:

    def __init__(self):


        self.root = tk.Tk()

        self.contacts = {}

        self.root.title("Contact Log")
        self.root.geometry("600x600")

        self.menubar = tk.Menu(self.root)

        self.filemenu = tk.Menu(self.menubar, tearoff=0)
        self.filemenu.add_command(label="Close", command=self.on_closing)
        self.filemenu.add_separator()
        self.filemenu.add_command(label="Close without question", command=exit)
        self.filemenu.add_separator()
        self.filemenu.add_command(label="Add", command=self.add_contact)
        self.filemenu.add_separator()
        self.filemenu.add_command(label="Delete", command=self.delete_contact)
        self.filemenu.add_separator()
        self.filemenu.add_command(label="Search", command=self.search_contact)
        self.filemenu.add_separator()
        self.filemenu.add_command(label="Update", command=self.update_contact)
        self.filemenu.add_separator()
        self.filemenu.add_command(label="View", command=self.view_contacts)
        
        self.menubar.add_cascade(label="File", menu=self.filemenu)
        self.root.config(menu=self.menubar)

        self.Button = tk.Button(self.root, text="Add", font=("Arial", 18), command=self.add_contact)
        self.Button.pack(padx=10, pady=10)
        self.Button = tk.Button(self.root, text="Delete", font=("Arial", 18), command=self.delete_contact)  
        self.Button.pack(padx=10, pady=10)
        self.Button = tk.Button(self.root, text="Search", font=("Arial", 18), command=self.search_contact)  
        self.Button.pack(padx=10, pady=10)
        self.Button = tk.Button(self.root, text="Update", font=("Arial", 18), command=self.update_contact)
        self.Button.pack(padx=10, pady=10)
        self.Button = tk.Button(self.root, text="View", font=("Arial", 18), command=self.view_contacts) 
        self.Button.pack(padx=10, pady=10)

        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()

    def on_closing(self):
        if messagebox.askyesno(title = "Quit?", message = "Do you want to quit?"):
          self.root.destroy()  

    ##def clear(self):
        ##self.textbox.delete("1.0", tk.END)

    def add_contact(self):
        new_window = tk.Toplevel(self.root)
        new_window.title("Add Contact")
        new_window.geometry("400x300")

        frame = tk.Frame(new_window, padx=20, pady=20)
        frame.pack(expand=True, fill="both")

        tk.Label(frame, text="Name:").pack(pady=5)
        name_entry = tk.Entry(frame)
        name_entry.pack(pady=5)
        tk.Label(frame, text="Phone:").pack(pady=5)
        phone_entry = tk.Entry(frame)
        phone_entry.pack(pady=5)
        tk.Label(frame, text="Email:").pack(pady=5)
        email_entry = tk.Entry(frame)
        email_entry.pack(pady=5)

        def save_contact():
            name = name_entry.get()
            phone = phone_entry.get()
            email = email_entry.get()
            if name:
                self.contacts[name] = {'phone': phone, 'email': email}
                messagebox.showinfo("Success", f"Contact {name} added.")
                new_window.destroy()
            else:
                messagebox.showerror("Error", "Name cannot be empty.")

        save_button = tk.Button(frame, text="Save", command=save_contact)
        
        save_button.pack(pady=20)    

    def delete_contact(self):
        new_window = tk.Toplevel(self.root)
        new_window.title("Delete Contact")
        new_window.geometry("400x300")

        frame = tk.Frame(new_window, padx=20, pady=20)
        frame.pack(expand=True, fill="both")

        tk.Label(frame, text="Name:").pack(pady=5)
        name_entry = tk.Entry(frame)
        name_entry.pack(pady=5)
        
    
        def remove_contact():
            name = name_entry.get()
            if name in self.contacts:
                del self.contacts[name]
                messagebox.showinfo("Success", f"Contact {name} deleted.")
                new_window.destroy()
            else:
                messagebox.showerror("Error", f"Contact {name} not found.")
            
        deleteButton = tk.Button(frame, text="Delete", command=remove_contact)
        deleteButton.pack(pady=20)
        

    def search_contact(self):
        new_window = tk.Toplevel(self.root)
        new_window.title("View Contact")
        new_window.geometry("400x300")

        frame = tk.Frame(new_window, padx=20, pady=20)
        frame.pack(expand=True, fill="both")

        tk.Label(frame, text="Name:").pack(pady=5)
        name_entry = tk.Entry(frame)
        name_entry.pack(pady=5)

        def find_contact():
            name = name_entry.get()
            if name in self.contacts:
                contact = self.contacts[name]
                messagebox.showinfo("Contact Info", f"Name: {name}\nPhone: {contact['phone']}\nEmail: {contact['email']}")
            else:
                messagebox.showerror("Error", f"Contact {name} not found.")
        
        search_button = tk.Button(frame, text="Search", command=find_contact)
        search_button.pack(pady=20)

    def update_contact(self):
        new_window = tk.Toplevel(self.root)
        new_window.title("Update Contact")
        new_window.geometry("400x300")

        frame = tk.Frame(new_window, padx=20, pady=20)
        frame.pack(expand=True, fill="both")

        tk.Label(frame, text="Name:").pack(pady=5)
        name_entry = tk.Entry(frame)
        name_entry.pack(pady=5)
        tk.Label(frame, text="Phone:").pack(pady=5)
        phone_entry = tk.Entry(frame)
        phone_entry.pack(pady=5)
        tk.Label(frame, text="Email:").pack(pady=5)
        email_entry = tk.Entry(frame)
        email_entry.pack(pady=5)

        def change_contact():
            name = name_entry.get()
            phone = phone_entry.get()
            email = email_entry.get()
            if name in self.contacts:
                self.contacts[name] = {'phone': phone, 'email': email}
                messagebox.showinfo("Success", f"Contact {name} updated.")
                new_window.destroy()
            else:
                messagebox.showerror("Error", f"Contact {name} not found.")

        update_button = tk.Button(frame, text="Update", command=change_contact)
        update_button.pack(pady=20)     

    def view_contacts(self):
        new_window = tk.Toplevel(self.root)
        new_window.title("View Contacts")
        new_window.geometry("400x300")

        frame = tk.Frame(new_window, padx=20, pady=20)
        frame.pack(expand=True, fill="both")

        contacts_text = tk.Text(new_window)
        contacts_text.pack(pady=10, padx=10)
        for name, info in self.contacts.items():
            contacts_text.insert(tk.END, f"Name: {name}, Phone: {info['phone']}, Email: {info['email']}\n")

       
MyGUI()