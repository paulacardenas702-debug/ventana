import tkinter as tk 
from tkinter import ttk, messagebox

ventana = tk.Tk()
ventana.title("Confirmar salida")

def confirmar_salida(): # preguntar antes de cerrar
    if messagebox.askyesno("salir", "¿Desea cerrar la aplicacion?"): # pregunta al usuario
        ventana.destroy() # cerrar solo si el usuario confirma

ttk.Button(ventana, text="salir", command=confirmar_salida).pack(padx=30, pady=25) # empaquetar el boton de salida
ventana.protocol("WM_DELETE_WINDOW", confirmar_salida) # Clic en X
ventana.mainloop()




