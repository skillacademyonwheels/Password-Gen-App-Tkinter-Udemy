# ---------------------------- PASSWORD GENERATOR ------------------------------- #
from tkinter import *
from datetime import date,time,datetime
from tkinter import messagebox
import requests

SAGE = "#84994F"
YELLOW = "#FFE797"
ORANGE = "#FCB53B"
MAROON = "#A72703"
FONT_NAME = "Courier"

global counter
global website
global email
counter = 0

# ---------------------------- SAVE PASSWORD ------------------------------- #
def passwd_gen():
     
     url = "https://api.genratr.com/?length=8&uppercase&lowercase&special&numbers"
    
     passwd = ""
     entry_r3.insert(0,"")
     response = requests.get(url)
     passkey = response.json()
     if response.status_code == 200:
          passwd = passkey["password"]
          entry_r3.insert(0,passwd)
     else:
          passwd=""
          entry_r3.insert(0,"")



def save():
    passkey = passwd.get().strip()
    Website = website.get().strip()
    Email = email.get().strip()

    if  len(Website) > 2  and len(Email) > 5:
        its_ok = messagebox.askokcancel(title="Entry",message=f"Website: {Website} -- Email: {Email} -- Password: {passkey}")
        if its_ok:
                try:

                    with open("data.txt",'a+') as f:
                    #   print("#//"+"*"*10 + "//#")
                        f.write(f"TimeStamp: {datetime.now()} -- Website: {Website} -- Email: {Email} -- Password: {passkey} ")
                        f.write("\n"+"--"*10)
                        f.close()
                    
                except FileNotFoundError:
                    print("File Not Found")
                except Exception as e:
                    print("Error:",e)
                else:
                    messagebox.showinfo( title= "Success" ,message="Entry Added Successfully")
    else:
            messagebox.showerror(title="Error:",message="One or More Fields are Empty or Invalid")

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.minsize(width=300,height=400)
window.config(padx=20,pady=20,bg=SAGE)
window.title("Password Manager")

canvas = Canvas(width=200,height=200,background=SAGE,highlightthickness=0)
pass_img = PhotoImage(file="logo.png")
canvas.create_image(90,100,image=pass_img)
canvas.grid(row=0,column=1)

label_r1 = Label(text="Website",bg=SAGE ,fg=MAROON,font=(FONT_NAME,10))
label_r1.grid(row=1,column=0)

label_r2 = Label(text="Email/UserName",bg=SAGE ,fg=MAROON,font=(FONT_NAME,10))
label_r2.grid(row=2,column=0)

label_r3 = Label(text="Password",bg=SAGE ,fg=MAROON,font=(FONT_NAME,10))
label_r3.grid(row=3,column=0)

website = StringVar(value="")
entry_r1 = Entry(width=35,bg=YELLOW,fg=MAROON,font=(FONT_NAME,10),textvariable=website)
entry_r1.grid(row=1,column=1,columnspan=2)
entry_r1.focus()

email = StringVar(value="")
entry_r2 = Entry(width=35,bg=YELLOW,fg=MAROON,font=(FONT_NAME,10),textvariable=email)
entry_r2.grid(row=2,column=1,columnspan=2)


entry_r2.insert(0,"xyz@gmail.com")


passwd = StringVar(value="")
entry_r3 = Entry(width=21,bg=YELLOW,fg=MAROON, textvariable=passwd)
entry_r3.grid(row=3,column=1)


button_r3 = Button(text="Generate Password",command=passwd_gen)
button_r3.grid(row=3,column=2)

button_add = Button(text="Add",width=35, command=save)
button_add.grid(row=4,column=1,columnspan=2,pady=10)

window.mainloop()


