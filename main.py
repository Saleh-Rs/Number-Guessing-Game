from tkinter import *
from tkinter import messagebox
import random as rn

entry_number1 = None
entry_number2 = None
number = None
attempts = 0


def start():
    global number
    global entry_number1
    global entry_number2
    global attempts

    attempts = 0

    if entry1.get() == '' or entry2.get() == '':
        messagebox.showerror('خطا', 'ابتدا فیلد ها را پر کنید')
        return
    try:
        entry_number1 = int(entry1.get())
        entry_number2 = int(entry2.get())
    except ValueError:
        messagebox.showerror('خطا', 'فقط عدد وارد کنید')
        return
    number = rn.randint(entry_number1, entry_number2)
    label4.place(width=175, height=45, x=340, y=285)
    guess_entry.place(width=75, height=45, x=280, y=285)
    check_button.place(width=95, height=45, x=115, y=285)
    status_label.config(text=' : نتیجه')
    status_label.place(width=95, height=45, x=375, y=390)
    restart_button.place(width=180, height=50, x=320, y=500)
    entry1.config(state='disabled')
    entry2.config(state='disabled')


def check():

    global attempts
    attempts += 1
    global result_label

    if guess_entry.get() == '':
        messagebox.showerror('خطا', 'ابتدا حدس بزنید')
        return

    try:
        guess = int(guess_entry.get())
    except ValueError:
        messagebox.showerror('خطا', 'فقط عدد وارد کنید')
        return

    if not (entry_number1 <= guess <= entry_number2):
        messagebox.showerror('خطا', 'حدس شما در بازه ی انتخابی نیست')
        return

    if guess == number:
        result_label.config(
            text=f' ! شما در حدس {attempts} ام برنده شدید', fg="#085E00")
    elif guess > number:
        result_label.config(text='عدد من کوچکتر است', fg='black')
    else:
        result_label.config(text='عدد من بزرگتر است', fg='black')
    result_label.place(width=310, height=45, x=80, y=392)


def restart():
    global number
    number = None
    global attempts
    attempts = 0

    entry1.config(state='normal')
    entry2.config(state='normal')

    entry1.delete(0, END)
    entry2.delete(0, END)
    guess_entry.delete(0, END)

    result_label.config(text='')
    status_label.config(text='')

    label4.place_forget()
    guess_entry.place_forget()
    check_button.place_forget()
    entry1.focus()


def exitt():
    answer = messagebox.askyesno('خروج', 'آیا میخواهید از برنامه خارج شوید؟')
    if answer == True:
        window.destroy()


window = Tk()
window.geometry('580x580+500+250')
window.resizable(False, False)
window.title('Guessing Number Game')

label1 = Label(window, text='بازی حدس عدد',
               font=('', 23, 'bold'), bg="#E64900", fg="black")
label1.place(width=190, height=40, x=200, y=10)

line1 = Label(bg="#FF6A00").place(width=600, height=4, y=60)
line2 = Label(bg="#FF6A00").place(width=4, height=600, x=30)
line3 = Label(bg="#FF6A00").place(width=4, height=600, x=545)

label2 = Label(window, text='بازه عدد بین', font=('', 21, 'bold'))
label2.place(width=120, height=50, x=370, y=85)
label3 = Label(window, text='تا', font=('', 22, 'bold'))
label3.place(width=30, height=50, x=250, y=85)

entry1 = Entry(window, font=('', 20, 'bold'), justify='center')
entry1.place(width=75, height=45, x=285, y=85)
entry1.focus()

entry2 = Entry(window, font=('', 20, 'bold'), justify='center')
entry2.place(width=75, height=45, x=170, y=85)

start_button = Button(window, text='شروع', font=(
    '', 20, 'bold'), bg="#672800", fg='white', command=start)
start_button.place(width=85, height=45, x=250, y=170)

label4 = Label(window, text=' : حدس شما', font=('', 21, 'bold'))

guess_entry = Entry(window, font=('', 20, 'bold'), justify='center')

check_button = Button(window, text='بررسی', font=(
    '', 21, 'bold'), bg='#672800', fg='white', command=check)

status_label = Label(window, text=' : نتیجه', font=('', 20, 'bold'))

result_label = Label(window, font=('', 20, 'bold'))

restart_button = Button(window, text='شروع دوباره', font=(
    '', 21, 'bold'), bg='#672800', fg='white', command=restart)

exit_button = Button(window, text='خروج از برنامه', font=(
    '', 21, 'bold'), bg="#b21313", fg='white', command=exitt)
exit_button.place(width=180, height=50, x=100, y=500)

main_exit_button = (window.protocol('WM_DELETE_WINDOW', exitt))

mainloop()
