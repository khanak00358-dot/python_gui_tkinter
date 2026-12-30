from tkinter import *
from PIL import ImageTk , Image
from tkinter import messagebox

def handle_login():
    email = email_input.get()
    password = password_input.get()

    if email == 'khanak@123' and password == '1234':
        messagebox.showinfo('Yayyy','Login Successful')
    else:
        messagebox.showerror('Error','Login Failed')

root = Tk()

root.title("login form")
root.iconbitmap("favicon.ico")

root.geometry('500x500')
root.configure(background='black')

img = Image.open('stars.jpg')
resized_img = img.resize((100, 100))

img = ImageTk.PhotoImage(resized_img)

img_label = Label(root,image=img)
img_label.pack(pady=(10,10))

text_label = Label(root,text= 'Stars', fg='white', bg='black')
text_label.pack(pady=(10,10))

text_label.config(font=('courier new',20))

email_label = Label(root,text='Enter Email',fg='white',bg='black')
email_label.pack(pady=(20,5))
email_label.config(font=('courier new',15))

email_input = Entry(root,width=50)
email_input.pack(ipady=7,pady=(1,15))

password_label = Label(root,text='Enter Password',fg='white',bg='black')
password_label.pack(pady=(20,5))
password_label.config(font=('courier new',15))

password_input = Entry(root,width=50)
password_input.pack(ipady=6,pady=(1,15))

login_btn = Button(root,text='Login Here',bg='white',fg='black',width=20,height=2, command=handle_login)
login_btn.pack(pady=(10,20))
login_btn.config(font=('courier new',10))


root.mainloop()