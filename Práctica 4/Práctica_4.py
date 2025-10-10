import tkinter as tk
from tkinter import messagebox
import mysql.connector #Libreria para conexión de base de datos

def insertarregistro(nombre, apellidos, estatura, edad, telefono, genero):
   try:
       conexion= mysql.connector.Connect(
           host="localhost",
           user="root",
           password="",
           database="formularioAvanzada",
           port="3007")
       cursor= conexion.cursor()
       stringQuery = "INSERT INTO registro_usuarios(nombre, apellidos, estatura, edad, telefono, genero) VALUES(%s, %s, %s, %s, %s, %s)"
       valores = "nombre, apellidos, estatura, edad, telefono, genero"
       cursor.execute(stringQuery, valores)
       conexion.commit()
       conexion.close()
       messagebox.showinfo("Insercion correcta a la base de datos", "Los datos fueron guardados")
   except mysql.connector.Error as err:
       messagebox.showerror("Error de conexión a la base de datos", f"El error encontrado es: {err}")

## Definici�n de funciones
def limpiar_campos():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)

def borrar_fun():
    limpiar_campos()
def guardar_valores():
    # Obtener valores desde los entrys
    nombre = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    estatura = tbEstatura.get()
    telefono = tbTelefono.get()
    # Obtener el genero de los RadioButtons
    genero = ""
    if var_genero.get() == 1:
        genero = "Hombre"
    elif var_genero.get() == 2:
        genero = "Mujer"
    # Generar la cadena de caracteres
    datos = "Nombres: " + nombre + "\n" + "Apellidos: " + apellidos + "\n" + "Edad: " + edad + " anos" + "\n" + "Estatura: " + estatura + "\n" + "Telefonos: " + telefono + "\n"
    # Guardar los datos en el archivo TXT
    with open("302024Datos.txt", "w") as archivo:
        archivo.write(datos + "\n")
    # Mostrar mensaje de confirmaci�n
    messagebox.showinfo("Informacion", "Datos guardados con exito: \n\n" + datos)
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)
    insertarregistro(nombre, apellidos, estatura, edad, telefono, genero)

### Creaci�n de Ventana
ventana = tk.Tk()
ventana.geometry("520x580")
ventana.title("Formulario V1.0")

### Crear variable para el RadioButton
var_genero = tk.IntVar()

### Creaci�n de etiquetas y campos de entrada
lbNombre = tk.Label(ventana, text="Nombres :")
lbNombre.pack()
tbNombre = tk.Entry()
tbNombre.pack()

lbApellidos = tk.Label(ventana, text="Apellidos :")
lbApellidos.pack()
tbApellidos = tk.Entry()
tbApellidos.pack()

lbTelefono = tk.Label(ventana, text="Telefono :")
lbTelefono.pack()
tbTelefono = tk.Entry()
tbTelefono.pack()

lbEdad = tk.Label(ventana, text="Edad :")
lbEdad.pack()
tbEdad = tk.Entry()
tbEdad.pack()

lbEstatura = tk.Label(ventana, text="Estatura :")
lbEstatura.pack()
tbEstatura = tk.Entry()
tbEstatura.pack()

lbGenero = tk.Label(ventana, text="Genero")
lbGenero.pack()
rbHombre = tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value=1)
rbHombre.pack()
rbMujer = tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value=2)
rbMujer.pack()

### Creaci�n de Botones
btnBorrar = tk.Button(ventana, text="Borrar valores", command=borrar_fun)
btnBorrar.pack()

btnGuardar = tk.Button(ventana, text="Guardar", command=guardar_valores)
btnGuardar.pack()

### Ejecuci�n de ventana
ventana.mainloop()
