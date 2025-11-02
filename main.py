from tkinter import *
from datetime import date
from tkinter.ttk import Combobox 
import datetime
import tkinter as tk 
from tkinter import ttk
import os 
import info
from tkinter import messagebox
from MySQL import * 

import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

import numpy as np 
from matplotlib.figure  import Figure
import matplotlib as plt 

from backend import *


    

background ="#f0ddd5"
framebg="#62a7ff"
framefg="#fefbfb"

root =Tk()
root.title("Heart_Attack_Prediction_System")
root.geometry("1450x730+50+30")
root.resizable(False,False)
root.config(bg=background)

def analysis():
    global prediction
    name=Name.get()
    D1=Date.get()
    today=datetime.date.today()
    A=today.year-DOB.get()
    
    try:
        B=Selection()
    except:
        messagebox.showinfo("missing","Please select gender!!")
        return
    
    try:
        F=Selection2()
    except:
        messagebox.showinfo("missing","Please select fbs!!")
        return
    
    try:
       I =Selection3()
    except:
        messagebox.showinfo("missing","Please select exang!!")
        return
    
    try:
       C =int(Selection4())
    except:
        messagebox.showinfo("missing","Please select cp!!")
        return
    
    try:
       G =int(restecg_combobox.get())
    except:
        messagebox.showinfo("missing","Please select restcp!!")
        return    
    
    try:
       K =int(Selection5())
    except:
        messagebox.showinfo("missing","Please select shope!!")
        return
    
    
    try:
       L =int(ca_combobox.get())
    except:
        messagebox.showinfo("missing","Please select Ca!!")
        return
    
    try:
       M =int(thal_combobox.get())
    except:
        messagebox.showinfo("missing","Please select thal!!")
        return  
    
    try:
       D =int(Trestbps.get())
       E =int(Chol.get())
       H =int(Thalach.get())
       J =int(Oldpeak.get())
    except:
        messagebox.showinfo("missing","few missing data entry!!")
        return  
    

    ##### First Graph ######
    f =Figure(figsize=(5,5),dpi=100)
    a=f.add_subplot(111)
    a.plot(["Sex","fbs","exang"],[B,F,I])
    canvas=FigureCanvasTkAgg(f)
    canvas.get_tk_widget().pack(side=tk.BOTTOM,fill=tk.BOTH,expand=True)
    canvas._tkcanvas.place(width=250,height=250,x=600,y=240)
    
    
      ##### Second Graph ######
    f2 =Figure(figsize=(5,5),dpi=100)
    a2=f2.add_subplot(111)
    a2.plot(["age","trestbps","chol","thalach"],[A,D,E,H])
    canvas2=FigureCanvasTkAgg(f2)
    canvas2.get_tk_widget().pack(side=tk.BOTTOM,fill=tk.BOTH,expand=True)
    canvas2._tkcanvas.place(width=250,height=250,x=860,y=240)
    
    
    ##### third Graph ######
    f3 =Figure(figsize=(5,5),dpi=100)
    a3=f3.add_subplot(111)
    a3.plot(["oldpeak","resticg","cp"],[J,G,C])
    canvas3=FigureCanvasTkAgg(f3)
    canvas3.get_tk_widget().pack(side=tk.BOTTOM,fill=tk.BOTH,expand=True)
    canvas3._tkcanvas.place(width=250,height=250,x=600,y=470)
    
    
    ##### fouth Graph ######
    f4 =Figure(figsize=(5,5),dpi=100)
    a4=f4.add_subplot(111)
    a4.plot(["slope","ca","thal"],[K,L,M])
    canvas4=FigureCanvasTkAgg(f4)
    canvas4.get_tk_widget().pack(side=tk.BOTTOM,fill=tk.BOTH,expand=True)
    canvas4._tkcanvas.place(width=250,height=250,x=860,y=470)
    
    
    #############  Input data ##############
    
    input_data=(A,B,C,D,E,F,G,H,I,J,K,L,M)
    input_data_as_numpy_array=np.asarray(input_data)
    # reshaping the array as we are predicting for one instance
    input_data_reshaped=input_data_as_numpy_array.reshape(1,-1)
    
    prediction=model.predict(input_data_reshaped)
    print(prediction[0])
    
    if (prediction[0]==0):
        print("The person does not have a heart disease")
        report.config(text=f"Report : {0}",fg="#8dc63f")
        report1.config(text=f"{name} does not have a heart disease",fg="black")   
    else:
        print("The person has a heart disease")
        report.config(text=f"Report : {1}",fg="red")
        report1.config(text=f"{name} has a heart disease",fg="black")    
    
    
    
#######################################  info button Function #################################################
def Info():
    info.Info_win(root)
    
#######################################  Logout The Window ####################################################
def Logout():
    root.destroy()
    
######################################### Clear ##############################################################
def Clear():
    Name.get("")
    DOB.get("")
    Trestbps.get("")
    Chol.get("")
    Thalach.set("")
    Oldpeak.set("")
    

######################################### Save Function ######################################################
def save_fun():
    B2=Name.get()
    C2=Date.get()
    D2=DOB.get()
    
    
    today=datetime.date.today()
    E2=today.year-DOB.get()
    
    try:
        F2=Selection()
    except:
        messagebox.showinfo("missing data","Please select Gender!!")
    
    try:
        J2=Selection2()  
    except:
        messagebox.showinfo("missing data","Please select fbs!!")             
    
    try:
       M2=Selection3()          
    except:
        messagebox.showinfo("missing data","Please select exang!!")
        
    try:
       G2 =Selection4() 
    except:
        messagebox.showinfo("missing data","Please select cp!!")
    
    try:
        K2 =restecg_combobox.get()
    except:
        messagebox.showinfo("missing data","Please select restcp!!")
    
    try:
       O2=Selection5()
    except:
        messagebox.showinfo("missing data","Please select shope!!")
        
    try:
       P2=ca_combobox.get()
    except:
        messagebox.showinfo("missing data","Please select Ca!!")
        
    try:
       Q2 =thal_combobox.get()
    except:
        messagebox.showinfo("missing data","Please select thal!!")
    
    
    H2 =Trestbps.get()
    I2=Chol.get()
    L2=Thalach.get()
    N2=float(Oldpeak.get())
    
    Save_Data_MySql(B2,C2,int(D2),E2,F2,G2,int(H2),int(I2),J2,int(K2),int(L2),M2,N2,int(O2),int(P2),int(Q2))
    
    Clear()
    
    root.destroy()
    os.system("main.py")



    #############  Input data ##############

#$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$

# icon
image_icon=PhotoImage(file="Images//icon.png")
root.iconphoto(False,image_icon)

## Haeder Image

Logo=PhotoImage(file="D:\Data Scientist\Project\Heart_Attack_Prediction_System\Images\header.png")
myimage=Label(image=Logo,bg=background)
myimage.place(x=0,y=0)

# frame 3

Heading_entry=Frame(root,width=800,height=190,bg="#df2d4b")
Heading_entry.place(x=600,y=20)

Label(Heading_entry,text="Registration No. :",font="arial 13",bg="#df2d4b",fg=framefg).place(x=30,y=0)

Label(Heading_entry,text="Date :",font="arial 13",bg="#df2d4b",fg=framefg).place(x=430,y=0)

Label(Heading_entry,text="Patient Name : ",font="arial 13",bg="#df2d4b",fg=framefg).place(x=30,y=90)

Label(Heading_entry,text="Birth Year :",font="arial 13",bg="#df2d4b",fg=framefg).place(x=430,y=90)


Entry_image=PhotoImage(file="D:\Data Scientist\Project\Heart_Attack_Prediction_System\Images\Rounded Rectangle 1.png")
Entry_image1=PhotoImage(file="D:\Data Scientist\Project\Heart_Attack_Prediction_System\Images\Rounded Rectangle 2.png")

Label(Heading_entry,image=Entry_image,bg="#df2d4b").place(x=20,y=30)
Label(Heading_entry,image=Entry_image,bg="#df2d4b").place(x=430,y=30)

Label(Heading_entry,image=Entry_image1,bg="#df2d4b").place(x=20,y=120)
Label(Heading_entry,image=Entry_image1,bg="#df2d4b").place(x=430,y=120)

Registrstion=IntVar()
reg_Entry=Entry(Heading_entry,textvariable=Registrstion,width=15,font="arial 15",bg="#0e5363",fg="white",bd=0)
reg_Entry.place(x=30,y=40)

Date=StringVar()
today=date.today()
D1=today.strftime("%d/%m/%Y")
date_Entry=Entry(Heading_entry,textvariable=Date,width=15,font="arial 15",bg="#0e5363",fg="white",bd=0)
date_Entry.place(x=500,y=45)
Date.set(D1)

Name=StringVar()
Name_Entry=Entry(Heading_entry,textvariable=Name,width=20,font="arial 20",bg="#ededed",fg="#222222",bd=0)
Name_Entry.place(x=30,y=130)


DOB=IntVar()
DOB_Entry=Entry(Heading_entry,textvariable=DOB,width=20,font="arial 20",bg="#ededed",fg="#222222",bd=0)
DOB_Entry.place(x=450,y=130)


########################################### Body #########################################################

Detail_entry=Frame(root,width=490,height=260,bg="#dbe0e3")
Detail_entry.place(x=30,y=450)

########### Radio Button ###########

Label(Detail_entry,text="Sex :",font="arial 13",bg=framebg,fg=framefg).place(x=10,y=10)

Label(Detail_entry,text="fbs :",font="arial 13",bg=framebg,fg=framefg).place(x=180,y=10)

Label(Detail_entry,text="exang :",font="arial 13",bg=framebg,fg=framefg).place(x=335,y=10)

def Selection():
    if gen.get()==1:
        Gen=1
        return(Gen)
        print(Gen)
    elif gen.get()==2:
        Gen=0
        return(Gen)
        print(Gen)
    else:
        print(Gen)

def Selection2():
    if fbs.get()==1:
        Fbs=1
        return(Fbs)
        print(Fbs)
    elif fbs.get()==2:
        Fbs=0
        return(Fbs)
        print(Fbs)
    else:
        print(Fbs)

def Selection3():
    if exang.get()==1:
        Exang=1
        return(Exang)
        print(Exang)
    elif exang.get()==2:
        Exang=0
        return(Exang)
        print(Exang)
    else:
        print(Exang)


gen =IntVar()
R1=Radiobutton(Detail_entry,text="Male",variable=gen,value=1,command=Selection)
R2=Radiobutton(Detail_entry,text="Female",variable=gen,value=2,command=Selection)
R1.place(x=43,y=10)
R2.place(x=93,y=10)


fbs =IntVar()
R3=Radiobutton(Detail_entry,text="Ture",variable=fbs,value=1,command=Selection2)
R4=Radiobutton(Detail_entry,text="False",variable=fbs,value=2,command=Selection2)
R3.place(x=213,y=10)
R4.place(x=263,y=10)


exang =IntVar()
R5=Radiobutton(Detail_entry,text="Yes",variable=exang,value=1,command=Selection3)
R6=Radiobutton(Detail_entry,text="No",variable=exang,value=2,command=Selection3)
R5.place(x=387,y=10)
R6.place(x=430,y=10)


############### Combobox ###########

Label(Detail_entry,text="Cp :",font="arial 13",bg=framebg,fg=framefg).place(x=10,y=50)
Label(Detail_entry,text="restecg:",font="arial 13",bg=framebg,fg=framefg).place(x=10,y=90)
Label(Detail_entry,text="slope:",font="arial 13",bg=framebg,fg=framefg).place(x=10,y=130)
Label(Detail_entry,text="ca:",font="arial 13",bg=framebg,fg=framefg).place(x=10,y=170)
Label(Detail_entry,text="thal:",font="arial 13",bg=framebg,fg=framefg).place(x=10,y=210)

def Selection4():
    if cp_combobox.get()=="0 = typical":
        return(0)
    elif cp_combobox.get()=="1 = atypical ":
        return(1)
    elif cp_combobox.get()=="2 = non-anginal ":
        return(2)
    elif cp_combobox.get()=="3 = asmptomstic ":
        return(3)
    else:
        return(Exang)
    
def Selection5():
    if slope_combobox.get()=="0 = Upsloping":
        return(0)
    elif slope_combobox.get()=="1 = flat":
        return(1)
    elif slope_combobox.get()=="2 = Downsloping":
        return(2)
    else:
        return(Exang)

cp_combobox=Combobox(Detail_entry,values=["0 = typical","1 = atypical ","2 = non-anginal ","3 = asmptomstic "],font="arial 12",state='r',width=14)
restecg_combobox=Combobox(Detail_entry,values=["0","1","2"],font="arial 12",state='r',width=11)
slope_combobox=Combobox(Detail_entry,values=["0 = Upsloping", "1 = flat","2 = Downsloping"],font="arial 12",state='r',width=12)
ca_combobox=Combobox(Detail_entry,values=["0","1","2","3","4"],font="arial 12",state='r',width=14)
thal_combobox=Combobox(Detail_entry,values=["0","1","2","3"],font="arial 12",state='r',width=14)

cp_combobox.place(x=50,y=50)
restecg_combobox.place(x=80,y=90)
slope_combobox.place(x=70,y=130)
ca_combobox.place(x=50,y=170)
thal_combobox.place(x=50,y=210)


#############################  Data Entry ################################3

Label(Detail_entry,text="Smoking",font="arial 13",bg="#dbe0e3",fg="black",width=7).place(x=240,y=50)
Label(Detail_entry,text="Trestbps",font="arial 13",bg=framebg,fg=framefg,width=7).place(x=240,y=90)
Label(Detail_entry,text="Chol",font="arial 13",bg=framebg,fg=framefg,width=7).place(x=240,y=130)
Label(Detail_entry,text="Thalach",font="arial 13",bg=framebg,fg=framefg,width=7).place(x=240,y=170)
Label(Detail_entry,text="Oldpeak",font="arial 13",bg=framebg,fg=framefg,width=7).place(x=240,y=210)

Trestbps=StringVar()
Chol=StringVar()
Thalach=StringVar()
Oldpeak=StringVar()

Trestbps_Entry=Entry(Detail_entry,textvariable=Trestbps,font="arial 15",width=10,bg="#ededed",fg="#222222",bd=0)
Chol_Entry=Entry(Detail_entry,textvariable=Chol,font="arial 15",width=10,bg="#ededed",fg="#222222",bd=0)
Thalach_Entry=Entry(Detail_entry,textvariable=Thalach,font="arial 15",width=10,bg="#ededed",fg="#222222",bd=0)
Oldpeak_Entry=Entry(Detail_entry,textvariable=Oldpeak,font="arial 15",width=10,bg="#ededed",fg="#222222",bd=0)
Trestbps_Entry.place(x=320,y=90)
Chol_Entry.place(x=320,y=130)
Thalach_Entry.place(x=320,y=170)
Oldpeak_Entry.place(x=320,y=210)

#############################################################################################################
square_report_image=PhotoImage(file="Images/Report.png")
report_background=Label(image=square_report_image,bg=background)
report_background.place(x=1120,y=340)

report=Label(root,font="arial 25",bg="white",fg="#8dc63f")
report.place(x=1170,y=550)

report1=Label(root,font="arial 10",bg="white")
report1.place(x=1130,y=550)

##########################################Graph####################################################################

graph_image=PhotoImage(file="Images/graph.png")
Label(image=graph_image).place(x=600,y=270)
Label(image=graph_image).place(x=860,y=270)
Label(image=graph_image).place(x=600,y=500)
Label(image=graph_image).place(x=860,y=500)



################################ Button ########################################################################

analysis_image=PhotoImage(file="Images/Analysis.png")
Button(root,image=analysis_image,bd=0,bg=background,cursor="hand2",command=analysis).place(x=1130,y=240)

########################info Button ########################################################################

info_image=PhotoImage(file="Images/info.png")
Button(root,image=info_image,bd=0,bg=background,cursor="hand2",command=Info).place(x=10,y=240)



######################## save Button ########################################################################

save_image=PhotoImage(file="Images/save.png")
Button(root,image=save_image,bd=0,bg=background,cursor="hand2",command=save_fun).place(x=1370,y=250)

###################################  Smoking Button ###########################################################

button_mode = True
choice="smoking"

def changemode():
    global button_mode
    global choice
    if button_mode:
        choice="non-smoking"
        mode.config(image=non_smoking_icon,activebackground="white")
        button_mode=False
    else:
        choice="smoking"
        mode.config(image=smoking_icon,activebackground="white")
        button_mode=True

smoking_icon=PhotoImage(file="D:\\Data Scientist\\Project\\Heart_Attack_Prediction_System\\Images\\smoker.png")
non_smoking_icon=PhotoImage(file="D:\\Data Scientist\\Project\\Heart_Attack_Prediction_System\\Images\\non-smoker.png")

mode=Button(root,image=smoking_icon,bg="#dbe0e3",bd=0,cursor="hand2",command=changemode)
mode.place(x=350,y=495)


############################################  LogOut #############################################

logout_icon=PhotoImage(file="D:\\Data Scientist\\Project\\Heart_Attack_Prediction_System\\Images\\logout.png")
logout_button=Button(root,image=logout_icon,bg="#1e2d75",cursor="hand2",command=Logout)
logout_button.place(x=1390,y=60)




root.mainloop()
