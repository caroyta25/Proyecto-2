
from tkinter import *
from tkinter import messagebox
import sqlite3
conn=sqlite3.connect("resultado.db")
cursor=conn.cursor()
ventana=Tk()
ventana.title("ejercicio")
ventana.geometry("400x600")
#codigo del sistema
ventana.config(bd=25)
#definir funciones


def sumar():
    try:
        resultado.set(float(numero1.get())+float(numero2.get())+float(numero3.get()))
        mostrarResultado()
        conn.execute('''INSERT INTO calculos (numero1, numero2, numero3, operacion, resultado) VALUES''')
    except:
        messagebox.showerror("error","introduce bien los datos")
        numero1.set("")
        numero2.set("")
        numero3.set("")
    
def restar():
    try:
        resultado.set(float(numero1.get())-float(numero2.get())-float(numero3.get()))
        #mostrar resultado()
        mostrarResultado()
        conn.execute('''INSERT INTO calculos (numero1, numero2, numero3, operacion, resultado) VALUES''')
    except:
        messagebox.showerror("error","introduce bien los datos")
        numero1.set("")
        numero2.set("")
        numero3.set("")

def multiplicar():
    try:
        resultado.set(float(numero1.get())*float(numero2.get())*float(numero3.get()))
        #mostrar resultado()
        mostrarResultado()
        conn.execute('''INSERT INTO calculos (numero1, numero2, numero3, operacion, resultado) VALUES''')
    except:
        messagebox.showerror("error","introduce nbien los datos")
        numero1.set("")
        numero2.set("")
        numero3.set("")

def dividir():
    try:
        resultado.set(float(numero1.get())/float(numero2.get())/float(numero3.get()))
        #mostrar resultado()
        mostrarResultado()
        conn.execute('''INSERT INTO calculos (numero1, numero2, numero3, operacion, resultado) VALUES''')
    except:
        messagebox.showerror("error","introduce nbien los datos")
        numero1.set("")
        numero2.set("")
        numero3.set("")

def mostrarResultado():
    messagebox.shawinfo("resultado",f"el resultado de la operacion es:{resultado.get()}")


numero1=StringVar()
numero2=StringVar()
numero3=StringVar()
resultado=StringVar()
numero1.set("")
numero2.set("")
numero3.set("")
#crear marco
marco=Frame(ventana,width=250,height=200)
marco.config(
    padx=15,
    pady=15,
    bd=5,
    relief=SOLID
)
marco.pack(side=TOP,anchor=CENTER)
marco.pack_propagate(False)
Label(marco,text="Primer numero").pack()
Entry(marco,textvariable=numero1,justify="center").pack()
Label(marco,text="Segundo numero").pack()
Entry(marco,textvariable=numero2,justify="center").pack()
Label(marco,text="Tercer numero").pack()
Entry(marco,textvariable=numero3,justify="center").pack()

Button(marco,text="sumar",command=sumar).pack(side="left",fill=X,expand=YES)
Button(marco,text="restar",command=restar).pack(side="left",fill=X,expand=YES)
Button(marco,text="multiplicacion",command=multiplicar).pack(side="left",fill=X,expand=YES)
Button(marco,text="division",command=dividir).pack(side="left",fill=X,expand=YES)

ventana.mainloop()


