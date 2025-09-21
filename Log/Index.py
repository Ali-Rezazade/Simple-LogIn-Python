from tkinter import *
from tkinter import messagebox as msg
import DataBase

#-------------------------setting---------------------------
root = Tk()
root.geometry('500x300')
root.resizable(width=False , height=False)
root.title('Menu')
#-------------------------functions---------------------------
def sign():

    root.withdraw()
    global root2
    root2 = Toplevel(root)
    root2.geometry('500x300')
    root2.resizable(width=False, height=False)
    root2.title('SignIn')
    back_root_btn = Button(root2,text='BackToMenu!', fg='red' , border=2,font=('Arial',15),command=root.deiconify)
    global password_entry,name_entry
    back_root_btn.place(x=10,y=10)
    name_entry = Entry(root2)
    name_entry.place(x=150,y=120)
    name_label = Label(root2,text='UserName:',font=('Arial',10))
    name_label.place(x=80,y=120)

    password_entry = Entry(root2)
    password_entry.place(x=150,y=150)
    password_label = Label(root2,text='Set a Password:',font=('Arial',10))
    password_label.place(x=50,y=150)

    submit_btn = Button(root2,text='Submit!', fg='white' ,bg='black', border=2,font=('Arial',15),command=set_sign)
    submit_btn.place(x = 80 , y=200)

def log():

    root.withdraw()
    global root3
    root3 = Toplevel(root)
    root3.geometry('500x300')
    root3.resizable(width=False, height=False)
    root3.title('LogIn')
    back_root_btn = Button(root3,text='BackToMenu!', fg='red' , border=2,font=('Arial',15),command=root.deiconify)
    back_root_btn.place(x=10,y=10)
    global check_name,check_password
    check_name = Entry(root3)
    check_name.place(x=150,y=120)
    name_label = Label(root3,text='UserName:',font=('Arial',10))
    name_label.place(x=80,y=120)

    check_password = Entry(root3)
    check_password.place(x=150,y=150)
    password_label = Label(root3,text='Password:',font=('Arial',10))
    password_label.place(x=80,y=150)

    check_btn = Button(root3,text='Check!', fg='white' ,bg='black', border=2,font=('Arial',15),command=set_log)
    check_btn.place(x = 80 , y=200)

def set_sign():
    got_name = name_entry.get()
    got_password = password_entry.get()

    if len(got_name) > 3 and len(got_password) >= 8:
        DataBase.add(got_name, got_password)
        msg.showinfo('Done', f'{got_name} added!')
        root2.withdraw()
        root.deiconify()
    else:
        msg.showerror('Failed','Enter Correct!')

def set_log():
    got_name = check_name.get()
    got_password = check_password.get()
    user = (got_name,got_password)
    if user in DataBase.read():
        msg.showinfo('Logged','WellCome!')
        root3.withdraw()
        quit()
    else:
        msg.showerror('error','Could not find this user!')

#-------------------------widgets---------------------------
HeaderApp = Label(root,text='Choose an Option!' , fg='red' , border=2,font=('Arial',15))
HeaderApp.pack()

EnterBtn = Button(root,text='LogIn',width=10,height=3,borderwidth=10,command=log)
EnterBtn.pack(pady=50)
SignBtn = Button(root,text='SignIn',width=10,height=3,borderwidth=10,command=sign)
SignBtn.pack()




root.mainloop()
