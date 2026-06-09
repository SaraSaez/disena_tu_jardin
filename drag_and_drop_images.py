import tkinter as tk
from PIL import Image, ImageTk  

class DraggableModel:
    def __init__(self, canvas, ruta_imagen, x, y):
        self.canvas = canvas
        self.ruta_imagen = ruta_imagen
        self.x = x
        self.y = y
        self.drag_data = {"x": 0, "y": 0}
        self.create_model()
    
    def create_model(self):
        #Abrimos la imagen con Pillow
        self.imagen_pil = Image.open(self.ruta_imagen)
        
        # Redimensionar la imagen a 100x100 píxeles 
        self.imagen_pil = self.imagen_pil.resize((100, 100))
        
        # Convertir la imagen de Pillow a un formato que Tkinter entienda
        # 'self.imagen_tk' debe ser una variable de clase (con self.) 
        # si no, Python la borra de la memoria y la imagen no se verá en pantalla.
        self.imagen_tk = ImageTk.PhotoImage(self.imagen_pil)
        
        # Dibujar la imagen en el Canvas
        # Se usa anchor="nw" (North-West) para que (x, y) sea la esquina superior izquierda
        self.model_id = self.canvas.create_image(
            self.x, 
            self.y, 
            image=self.imagen_tk, 
            anchor="nw"
        )
        
        # Los eventos 
        self.canvas.tag_bind(self.model_id, "<ButtonPress-1>", self.on_press)
        self.canvas.tag_bind(self.model_id, "<B1-Motion>", self.on_drag)
        
    def on_press(self, event):
        self.drag_data["x"] = event.x
        self.drag_data["y"] = event.y
    
    def on_drag(self, event):
        dx = event.x - self.drag_data["x"]
        dy = event.y - self.drag_data["y"]
        
        self.canvas.move(self.model_id, dx, dy)
        
        self.drag_data["x"] = event.x
        self.drag_data["y"] = event.y

def main():
    root = tk.Tk()
    root.title("Múltiples imágenes arrastrables")
    canvas = tk.Canvas(root, width=500, height=500)
    canvas.pack()
    
    rectangulo1 = DraggableModel(canvas, "casa1.jpg", 50, 50)
    rectangulo2 = DraggableModel(canvas, "casa2.jpg", 60, 60)
    rectangulo3 = DraggableModel(canvas, "casa3.JPEG", 50, 50)
    
    root.mainloop()

if __name__ == "__main__":
    main()