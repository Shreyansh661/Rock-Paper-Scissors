from tkinter import *
import random
win = Tk()
win.geometry("400x400")
win.title("Rock Paper Scissors")
win.configure(bg="#918d8d")

RockPaperScissors = Label(text="Rock Paper Scissors",bg="#918d8d",relief=RAISED,font=("Arial",20))
choise_list = ["🪨","📄","     ✂️","🪨","📄","     ✂️","🪨","📄","     ✂️"]
cpu_choise_lable = Label(text="📄",bg="#918d8d",relief=RAISED,height=1,width=2,font=("Arial",100))

player_choise_lable = Label(text="",bg="#918d8d",relief=RAISED,height=1,width=2,font=("Arial",100))

def rps():
    choise = random.choice(choise_list)
    cpu_choise_lable.configure(text=choise)


def rock():
    player_choise_lable.configure(text="🪨")
    rps()
def paper():
    player_choise_lable.configure(text="📄")
    rps()
def scissors():
    player_choise_lable.configure(text="     ✂️")
    rps()


b1=Button(text="🪨",bg="#918d8d",relief=RAISED,command=rock,width=17,fg="white",height=2)
b2=Button(text="📄",bg="#918d8d",relief=RAISED,command=paper,width=17,fg="white",height=2)
b3=Button(text="✂️",bg="#918d8d",relief=RAISED,command=scissors,width=17,fg="white",height=2)



RockPaperScissors.pack()
cpu_choise_lable.place(x=15,y=40)
player_choise_lable.place(x=220,y=40)

b1.place(x=0,y=220)
b2.place(x=130,y=220)
b3.place(x=260,y=220)

win.mainloop()