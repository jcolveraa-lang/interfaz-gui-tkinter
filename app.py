import tkinter as tk

# Crear ventana
ventana = tk.Tk()
ventana.title("Aplicación de Lista")
ventana.geometry("400x300")

# Etiqueta
label = tk.Label(ventana, text="Ingrese un dato:")
label.pack()

# Campo de texto
entrada = tk.Entry(ventana)
entrada.pack()

# Lista para mostrar datos
lista = tk.Listbox(ventana)
lista.pack(pady=10)

# Función agregar
def agregar():
    dato = entrada.get()
    if dato != "":
        lista.insert(tk.END, dato)
        entrada.delete(0, tk.END)

# Función limpiar
def limpiar():
    lista.delete(0, tk.END)

# Botón agregar
boton_agregar = tk.Button(ventana, text="Agregar", command=agregar)
boton_agregar.pack()

# Botón limpiar
boton_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar)
boton_limpiar.pack()

# Ejecutar ventana
ventana.mainloop()