# PROYECTO FINAL: SISTEMA CRUD CON TKINTER
# Nombre del sistema: CAFETERÍA CUTE
# Integrantes: Renata Zoé Valdés García y Grecia Avril Gutierrez Torres

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import scrolledtext
import os


# ============================================================
#  CONFIGURACIÓN (Día 1)
# ============================================================
NOMBRE_SISTEMA = "CAFETERÍA CUTE R&G"
INTEGRANTES = "Renata Valdés (al03089040) · Grecia Gutierrez (al07252385)"

FONDO = "white"
FONDO_GRIS = "#F2F2F2"
COLOR_TEXTO = "#333333"
COLOR_BOTON = "#c7966a"
COLOR_BOTON_MOUSE = "#E3892F"
COLOR_TEXTO_BOTON = "white"
COLOR_TITULOS = "#603405"

LETRA_TITULO = ("Trebuchet MS", 26, "bold")
LETRA_SUBTITULO = ("Trebuchet MS", 15, "bold")
LETRA_BOTON = ("Trebuchet MS", 13, "bold")
LETRA_NORMAL = ("Verdana", 11)

# Logo: archivo logo.png de 90 x 90 pixeles en la misma carpeta que este programa
ARCHIVO_LOGO = "logo.png"


# ============================================================
#  DATOS (Día 1)
#  Cada registro: [clave, nombre, categoría, precio, cantidad]
# ============================================================
CLAVE = 0
NOMBRE = 1
CATEGORIA = 2
PRECIO = 3
CANTIDAD = 4

PREFIJO_CLAVE = "PCC"

registros = [
    ["PCC001", "Espresso", "Bebidas", 50, 5],
    ["PCC002", "Pay de limón", "Postres", 45, 6],
    ["PCC003", "Caramel Brûlée Latte", "De temporada", 75, 10],
    ["PCC004", "Latte de vainilla", "Bebidas", 55, 8],
    ["PCC005", "Pay de manzana", "Postres", 45, 7],
    ["PCC006", "Mocha", "Bebidas", 60, 9],
    ["PCC007", "Chai Latte", "Bebidas", 67, 7],
    ["PCC008", "Chocolate caliente", "Bebidas", 45, 9],
    ["PCC009", "Flan", "Postres", 35, 0],
    ["PCC010", "Affogato", "Bebidas", 40, 2],
]


# ============================================================
#  FUNCIONES DE APOYO (ya están listas)
# ============================================================

def mostrar(texto):
    area_resultados.config(state="normal")
    area_resultados.delete("1.0", tk.END)
    area_resultados.insert(tk.END, texto)
    area_resultados.config(state="disabled")


def generar_clave():
    numero_mayor = 0
    for registro in registros:
        numero = int(registro[CLAVE][len(PREFIJO_CLAVE):])
        if numero > numero_mayor:
            numero_mayor = numero
    return PREFIJO_CLAVE + str(numero_mayor + 1).zfill(3)


def buscar_posicion(clave_buscada):
    for posicion in range(len(registros)):
        if registros[posicion][CLAVE] == clave_buscada.upper():
            return posicion
    return -1


def etiqueta(contenedor, texto, fila):
    tk.Label(contenedor, text=texto, font=LETRA_NORMAL, bg=FONDO_GRIS, fg=COLOR_TEXTO).grid(row=fila, column=0, sticky="e", pady=4)


def caja_texto(contenedor, fila, ancho=25):
    caja = tk.Entry(contenedor, font=LETRA_NORMAL, width=ancho, bg="white", fg=COLOR_TEXTO,
                    insertbackground=COLOR_TEXTO, relief="solid", bd=1)
    caja.grid(row=fila, column=1, pady=4, padx=(6, 0))
    return caja


def boton(contenedor, texto, funcion, fila, columna):
    ttk.Button(contenedor, text=texto, style="Sistema.TButton", command=funcion).grid(row=fila, column=columna, pady=12, padx=6)


def nueva_ventanita(titulo):
    ventanita = tk.Toplevel(ventana)
    ventanita.title(titulo)
    ventanita.config(bg=FONDO_GRIS, padx=20, pady=20)
    ventanita.resizable(False, False)
    ventanita.grab_set()
    tk.Label(ventanita, text=titulo, font=LETRA_SUBTITULO, bg=FONDO_GRIS, fg=COLOR_TITULOS).grid(row=0, column=0, columnspan=2, pady=(0, 12))
    return ventanita


# ============================================================
#  REGLAS DEL SISTEMA
# ============================================================

def es_numero_valido(texto):
    # Día 2: RS02 - Datos numéricos válidos
    # isdigit() revisar que el texto que pone el usuario sean números
    if texto.isdigit() and int(texto) > 0:
        return True
    return False 

def texto_alerta(cantidad):
    # Día 1: RS08 - Alertas de cantidad
    if cantidad == 0:
        return "Agotado"
    if cantidad > 0 and cantidad <= 3:
        return "Están por agotarse"
    else:
        return ""
   


def cumple_regla_propia(registro):
    # Día 3: RS10 - Regla propia de tu negocio
    if registro[CATEGORIA] == "Bebidas" and registro[CANTIDAD] < 4:
        return True
    return False


# ============================================================
#  BIENVENIDA
# ============================================================

def bienvenida():
    area_resultados.config(state="normal")
    area_resultados.delete("1.0", tk.END)
    area_resultados.tag_configure("titulo", font=("Trebuchet MS", 24, "bold"), foreground=COLOR_TITULOS, justify="center")
    area_resultados.tag_configure("centro", font=LETRA_NORMAL, foreground=COLOR_TEXTO, justify="center")
    area_resultados.insert(tk.END, "\nBienvenidos a " + NOMBRE_SISTEMA + "\n\n", "titulo")
    area_resultados.insert(tk.END, "Usa el menú de la izquierda para administrar los registros.\n", "centro")
    area_resultados.config(state="disabled")


# ============================================================
#  IMPRIMIR (Día 1)
# ============================================================

def imprimir():
     # mostrar("Día 1: aquí se muestra la tabla de registros.")

     if len(registros) == 0:
        mostrar("No hay registros")
     else:
         texto = "CLAVE\tNOMBRE\tCATEGORÍA\tPRECIO\tCANTIDAD\tALERTA\n"
         #Aquí empezamos a hacer el for para hacer el recorrido de todas las filas d elos 10 productos que di de alta
         for registro in registros:
             texto = texto + registro[CLAVE] + "\t" 
             texto = texto + registro[NOMBRE] + "\t"
             texto = texto + registro[CATEGORIA] + "\t"
             texto = texto + "$" + str(registro[PRECIO]) + "\t" # Convierto el precio que es un número en texto para poder ponerlo aquí
             texto = texto +  str(registro[CANTIDAD]) + "\t" # Convierto CANTIDAD que es un número en texto para poder ponerlo aquí
             texto = texto + texto_alerta(registro[CANTIDAD]) + "\t" + "\n" # Aquí pongo el mensaje de alerta del producto y brinco renglon
         
         #RS10 Regla propia
         if cumple_regla_propia(registro):
                texto = texto + "(Best seller)"
                texto = texto + "\n"

        #Al final de la tabla voy a poner el Total de registros o productos que tengo y di de alta, que eran 10 
         texto = texto + "\nTotal de registros o productos: " + str(len(registros))
         mostrar(texto)

    
# ============================================================
#  ALTAS (Día 2)
# ============================================================

def abrir_altas():
    ventanita = nueva_ventanita("Altas")

    clave_nueva = generar_clave()
    etiqueta(ventanita, "Clave:", 1)
    tk.Label(ventanita, text=clave_nueva, font=LETRA_NORMAL, bg=FONDO_GRIS, fg=COLOR_TEXTO).grid(row=1, column=1, sticky="w", pady=4, padx=(6, 0))

    etiqueta(ventanita, "Nombre:", 2)
    caja_nombre = caja_texto(ventanita, 2)

    etiqueta(ventanita, "Categoría:", 3)
    caja_categoria = caja_texto(ventanita, 3)

    etiqueta(ventanita, "Precio:", 4)
    caja_precio = caja_texto(ventanita, 4)

    etiqueta(ventanita, "Cantidad:", 5)
    caja_cantidad = caja_texto(ventanita, 5)


    def guardar():
        # Día 2: RS01, RS02 y RS03
        #mostrar("Día 2: aquí se guarda el registro.")
        nombre = caja_nombre.get().strip()
        categoria = caja_categoria.get().strip()
        precio = caja_precio.get().strip()
        cantidad = caja_cantidad.get().strip()

        #tenemos que llenar todos los campos si o si 
        if nombre == "" or categoria == "" or precio == "" or cantidad == "":
            messagebox.showerror("Error","Porfavor, llena todos los campos.", parent=ventanita)
        # R2 - Datos numéricos válidos
        elif not es_numero_valido(precio):
            messagebox.showerror("Error","El precio debe ser mayor a 0", parent=ventanita)
        #R3 - Confirmación de alta
        elif messagebox.askyesno("Confirmar", "Quieres guardar" + clave_nueva + "?", parent=ventanita):
            registros.append ([clave_nueva, nombre, categoria, int(precio), int(cantidad)])
            ventanita.destroy()
            imprimir()

    boton(ventanita, "Guardar", guardar, 10, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 10, 1)


# ============================================================
#  CONSULTAS (Día 2)
# ============================================================

def abrir_consultas():
    ventanita = nueva_ventanita("Consultas")

    etiqueta(ventanita, "Buscar:", 1)
    caja_busqueda = caja_texto(ventanita, 1)

    def buscar():
        # Día 2: RS06 - Búsqueda
        #mostrar("Día 2: aquí se muestran los resultados.")
        busqueda = caja_busqueda.get().strip() # Crear la variable búsqueda y usar la función caja_busqueda
        texto = "CLAVE\tNOMBRE\tCATEGORÍA\tPRECIO\tCANTIDAD\tALERTA\n"
        encontrados = 0
        # Crear un fpr para recorrer o revisar la tabla de los productos y hacer la búsqueda 
        for registro in registros:
            # usamos upper y lower busca en mayúsculas y minúsculas
            if registro[CLAVE] == busqueda.upper() or registro[CATEGORIA].lower() == busqueda.lower():
                texto = texto + registro[CLAVE] + "\t" 
                texto = texto + registro[NOMBRE] + "\t"
                texto = texto + registro[CATEGORIA] + "\t"
                texto = texto + "$" + str(registro[PRECIO]) + "\t" # Convierto el precio que es un número en texto para poder ponerlo aquí
                texto = texto +  str(registro[CANTIDAD]) + "\t" # Convierto CANTIDAD que es un número en texto para poder ponerlo aquí
                texto = texto + texto_alerta(registro[CANTIDAD]) + "\t" + "\n" # Aquí pongo el mensaje de alerta del producto y brinco renglon
                encontrados = encontrados + 1 # si encuentra algo se suma a la búsqueda
        # Y si no encuestras nada? Vamos a poner este otro if al mismo nivel que el for 
        if encontrados == 0:
            mostrar("No se encontró nada, intenta buscar otra cosa")
        else:
            mostrar(texto + "\nRegistros encontrados: " + str(encontrados))

        # esto no se modifica porque este botón es el que cierra la ventanita de busqueda
        ventanita.destroy()

    boton(ventanita, "Buscar", buscar, 2, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 2, 1)


# ============================================================
#  BAJAS (Día 3)
# ============================================================

def abrir_bajas():
    ventanita = nueva_ventanita("Bajas")

    etiqueta(ventanita, "Clave:", 1)
    caja_clave = caja_texto(ventanita, 1, 20)

    def eliminar():
        # Día 3: RS04 - Baja de un registro
        #mostrar("Día 3: aquí se elimina el registro.")
        clave = caja_clave.get().strip()
        posicion = buscar_posicion(clave)
        if posicion == -1:
            messagebox.showerror("Error","La clave no existe, busca otra", parent=ventanita)
        # y si si existe?
        elif messagebox.askyesno("Confirmar", "¿Confirmas que quieres eliminar" + registros[posicion][NOMBRE] + "?", parent=ventanita):
            registros.pop(posicion)
            ventanita.destroy()
            imprimir()
        else:
            messagebox.showinfo("Cancelado","Baja cancelada",parent=ventanita)

    boton(ventanita, "Eliminar", eliminar, 2, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 2, 1)


# ============================================================
#  CAMBIOS (Día 3)
# ============================================================

def abrir_cambios():
    ventanita = nueva_ventanita("Cambios")

    etiqueta(ventanita, "Clave:", 1)
    caja_clave = caja_texto(ventanita, 1, 20)

    campo_elegido = tk.IntVar(value=NOMBRE)
    opciones = [("Nombre", NOMBRE), ("Precio", PRECIO)]
    fila = 2
    for texto_opcion, numero_campo in opciones:
        tk.Radiobutton(ventanita, text=texto_opcion, variable=campo_elegido, value=numero_campo,
                       font=LETRA_NORMAL, bg=FONDO_GRIS, fg=COLOR_TEXTO, selectcolor="white",
                       activebackground=FONDO_GRIS).grid(row=fila, column=0, columnspan=2, sticky="w", padx=40)
        fila = fila + 1

    etiqueta(ventanita, "Nuevo valor:", 8)
    caja_nuevo = caja_texto(ventanita, 8, 20)

    def guardar_cambio():
        # Día 3: RS05
        clave = caja_clave.get().strip()
        nuevo_valor = caja_nuevo.get().strip()
        campo = campo_elegido.get()
        posicion = buscar_posicion(clave)
        if posicion == -1:
            messagebox.showerror("Error", "La clave no existe.", parent=ventanita)
        elif nuevo_valor == "":
            messagebox.showerror("Error", "Escribe el nuevo valor.", parent=ventanita )
        elif campo == PRECIO and not es_numero_valido(nuevo_valor):
            messagebox.showerror("Error", "El precio debe ser un númeromayor que 0.", parent=ventanita)
        else:
            if campo == PRECIO:
                registros[posicion][campo] = int (nuevo_valor)
            else:
                registros[posicion][campo] = nuevo_valor
            ventanita.destroy()
            imprimir()
       

    boton(ventanita, "Guardar", guardar_cambio, 9, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 9, 1)


# ============================================================
#  SALIR (Día 3)
# ============================================================

def salir():
    # Día 3: RS09 - Salir del sistema
    if messagebox.askyesno("Salir", "¿Estás seguro de que quieres salir del sistema?"):
        ventana.destroy()


# ============================================================
#  VENTANA PRINCIPAL (ya está lista)
# ============================================================

ventana = tk.Tk()
ventana.title(NOMBRE_SISTEMA)
ventana.geometry("1100x650")
ventana.config(bg=FONDO)

estilo = ttk.Style()
estilo.theme_use("clam")
estilo.configure("Sistema.TButton", font=LETRA_BOTON, background=COLOR_BOTON, foreground=COLOR_TEXTO_BOTON,
                 borderwidth=0, focuscolor=COLOR_BOTON, padding=(16, 8))
estilo.map("Sistema.TButton", background=[("active", COLOR_BOTON_MOUSE)])

encabezado = tk.Frame(ventana, bg=FONDO)
encabezado.pack(pady=15)

if os.path.exists(ARCHIVO_LOGO):
    imagen_logo = tk.PhotoImage(file=ARCHIVO_LOGO)
    ventana.iconphoto(False, imagen_logo)
    tk.Label(encabezado, image=imagen_logo, bg=FONDO).pack(side="left", padx=10)

tk.Label(encabezado, text=NOMBRE_SISTEMA, font=LETRA_TITULO, bg=FONDO, fg=COLOR_TITULOS).pack(side="left")

cuerpo = tk.Frame(ventana, bg=FONDO)
cuerpo.pack(fill="both", expand=True, padx=20)

menu = tk.Frame(cuerpo, bg=FONDO_GRIS, padx=15, pady=15)
menu.pack(side="left", fill="y")
tk.Label(menu, text="MENÚ", font=LETRA_SUBTITULO, bg=FONDO_GRIS, fg=COLOR_TITULOS).pack(pady=(0, 10))

botones = [
    ("Altas", abrir_altas),
    ("Bajas", abrir_bajas),
    ("Cambios", abrir_cambios),
    ("Consultas", abrir_consultas),
    ("Imprimir", imprimir),
    ("Salir", salir),
]
for texto_boton, funcion in botones:
    ttk.Button(menu, text=texto_boton, style="Sistema.TButton", width=12, command=funcion).pack(pady=6)

area_resultados = scrolledtext.ScrolledText(cuerpo, font=LETRA_NORMAL, bg=FONDO, fg=COLOR_TEXTO, wrap="none",
                                            tabs=(80, 290, 400, 480, 550, 680), padx=10, pady=10)
area_resultados.pack(side="left", fill="both", expand=True, padx=(15, 0))

tk.Label(ventana, text=INTEGRANTES, font=("Verdana", 10), bg=FONDO, fg="gray").pack(pady=10)

bienvenida()
ventana.mainloop()