import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from PIL import Image, ImageTk
import os
import gestor_datos
from drag_and_drop_images import DraggableModel 


class JardinApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Diseña tu Jardín")

        #Cargar los datos usando el gestor
        self.plantas_data = gestor_datos.cargar_base_de_datos()

        #Guardar las referencias de las imágenes para que no las borre el recolector de basura
        self.imagenes_plantas_tk = {}
        self.plantas_en_pantalla = []
        self.imagen_fondo_tk = None

        #Crear el contenedor principal
        self.contenedor = tk.Frame(root)
        self.contenedor.pack(padx=10, pady=10)

        #Hacer el panel lateral
        self.panel_plantas = tk.LabelFrame(self.contenedor, text="Elige tus plantas", padx=10, pady=10)
        self.panel_plantas.pack(side="left", fill="y", padx=(0, 10))

        # Desplegables dentro de 'self.panel_plantas'

        tk.Label(self.panel_plantas, text="Clima:", font=("Arial", 9, "bold")).pack(anchor="w", pady=(5, 0))
        self.combo_terreno = ttk.Combobox(self.panel_plantas, values=["Todos", "Seco", "Húmedo"], state="readonly")
        self.combo_terreno.current(0)
        self.combo_terreno.pack(fill="x", pady=2)

        tk.Label(self.panel_plantas, text="Terreno:", font=("Arial", 9, "bold")).pack(anchor="w", pady=(5, 0))
        self.combo_clima = ttk.Combobox(self.panel_plantas, values=["Todos", "Soleado", "Sombra", "Semisombra"], state="readonly")
        self.combo_clima.current(0)
        self.combo_clima.pack(fill="x", pady=2)

        # BOTÓN PARA FILTRAR
        self.boton_filtrar = tk.Button(
            self.panel_plantas, text="Filtrar", 
            command=self.filtrar_plantas, bg="#4CAF50", fg="white", font=("Arial", 9, "bold")
        )
        self.boton_filtrar.pack(fill="x", pady=(10, 15))

        # CONTENEDOR PARA LOS BOTONES DE LAS PLANTAS
        self.marco_botones_plantas = tk.Frame(self.panel_plantas)
        self.marco_botones_plantas.pack(fill="both", expand=True)

        # ZONA DERECHA (Canvas y Botón de Fondo)
        self.zona_derecha = tk.Frame(self.contenedor)
        self.zona_derecha.pack(side="right")
        
        # Canvas donde irá la foto del usuario (Metido en self.zona_derecha)
        self.canvas = tk.Canvas(self.zona_derecha, width=600, height=500, bg="#e0e0e0")
        self.canvas.pack(pady=10)
        
        # Mensaje inicial
        self.texto_inicial = self.canvas.create_text(
            300, 250, 
            text="Sube aquí la imagen de tu jardín, terraza o ventana\npara empezar a diseñar", 
            justify="center", 
            font=("Arial", 14, "italic"),
            fill="#666666"
        )
        
        #Botón para pedir la foto de su terreno al usuario
        self.boton_subir = tk.Button(
            self.zona_derecha, text="📸 Seleccionar foto", 
            command=self.subir_imagen_fondo, font=("Arial", 8, "bold"),
            bg="#42BC5C", fg="white", padx=10, pady=5
        )
        self.boton_subir.pack(pady=5)
        
        #Dibujar todas las plantas por primera vez al arrancar
        self.dibujar_botones_plantas(self.plantas_data)

    #Diversos tipos de fotos
    def subir_imagen_fondo(self):
        ruta_imagen = filedialog.askopenfilename(
            title="Selecciona la foto",
            filetypes=[("Imágenes", "*.jpg *.jpeg *.png *.bmp")]
        )
        
        if ruta_imagen:
            self.canvas.delete(self.texto_inicial)
            img_pil = Image.open(ruta_imagen).resize((600, 500), Image.Resampling.LANCZOS)
            self.imagen_fondo_tk = ImageTk.PhotoImage(img_pil)
            self.canvas.create_image(0, 0, anchor="nw", image=self.imagen_fondo_tk)
            print("Fondo cargado correctamente.")

        
    def añadir_planta_al_canvas(self, planta):
        if not self.imagen_fondo_tk:
            print("Por favor, selecciona primero una foto del espacio que quieres transformar.")
            return

        ruta_foto = gestor_datos.obtener_ruta_imagen(planta["nombre_imagen"])
        
        try:
            nueva_planta = DraggableModel(self.canvas, ruta_foto, 100, 100)
            self.plantas_en_pantalla.append(nueva_planta)
            print(f"Añadida al diseño: {planta['nombre']}")
        except Exception as e:
            print(f"No se pudo cargar la imagen para {planta['nombre']} en: {ruta_foto}", e)


    def dibujar_botones_plantas(self, lista_plantas):
        #Borra los botones anteriores y dibuja nuevos según la lista filtrada.
        # Limpiar los botones viejos
        for widget in self.marco_botones_plantas.winfo_children():
            widget.destroy()

        #Dibujar los nuevos
        for planta in lista_plantas:
            btn = tk.Button(
                self.marco_botones_plantas, 
                text=planta["nombre"], 
                command=lambda p=planta: self.añadir_planta_al_canvas(p),
                width=15,
                bg="#f0f0f0",
                anchor="w"
            )
            btn.pack(pady=2)


    def filtrar_plantas(self):
        #Filtra las plantas comparando el JSON con los desplegables.
        clima_elegido = self.combo_clima.get()
        terreno_elegido = self.combo_terreno.get()

        plantas_filtradas = []

        for planta in self.plantas_data:
            #Cada coincidencia debe usar su variable correspondiente
            coincide_clima = (clima_elegido == "Todos" or planta["clima"] == clima_elegido)
            coincide_terreno = (terreno_elegido == "Todos" or planta["terreno"] == terreno_elegido)

            #Validar que se cumplan ambas condiciones
            if coincide_clima and coincide_terreno:
                plantas_filtradas.append(planta)

        #Actualizar la pantalla con el resultado
        self.dibujar_botones_plantas(plantas_filtradas)


if __name__ == "__main__":
    root = tk.Tk()
    app = JardinApp(root)
    root.mainloop()