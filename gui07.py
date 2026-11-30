import tkinter as tk 
from tkinter import ttk 

ventana = tk.Tk()
ventana.title("Pestañas y seleccion")
notas = ttk.Notebook(ventana) # Administrador de pestañas 
notas.pack(fill="both", expand=True, padx=12, pady=12)
pagina1 = ttk.Frame(notas, padding=14)
pagina2 = ttk.Frame(notas, padding=14)
notas.add(pagina1, text="Registro") # Agregar primera pestaña 
notas.add(pagina2, text="Ayuda") #Agregar segunda pestaña

programa = ttk.Combobox(pagina1, values=["ADSO", "Progrmacion","Diseño Web"], state="readonly")
programa.pack(pady=8) # Lista no editable 
programa.current(0) # seleccionar primera opcion 
ttk.Label(pagina2, text="seleccione el programa del estudiante").pack()
ventana.mainloop()