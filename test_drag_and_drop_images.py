import pytest
import tkinter as tk
from drag_and_drop_images import DraggableModel

@pytest.fixture
#Una "fixture" en pytest permite preparar un entorno limpio 
def app_setup():
    root = tk.Tk()
    canvas = tk.Canvas(root, width=400, height=400)
    canvas.pack()

    #Crear una imagen de prueba
    model = DraggableModel(canvas, "casa1.jpg", 50, 50)
    #yield se utiliza dentro de las fixtures (las funciones que preparan el entorno de prueba) 
    #para dividir el trabajo en dos momentos: el antes y el después.
    yield root, canvas, model
    #Después de cada prueba, destruir la ventana para no dejar procesos colgados
    root.destroy()

def test_initial_position(app_setup):
    #Prueba para ver si el objeto se crea con las coordenadas correctas
    root, canvas, model = app_setup
    
    # Verificamos que las variables x e y del objeto guardan los valores iniciales
    assert model.x == 50
    assert model.y == 50

def test_drag_movement(app_setup):
    #Simular que el ratón arrastra en el movimiento y que el objeto se mueve
    root, canvas, model = app_setup
    
    #Simular el evento de hacer CLIC en la coordenada (60, 60)
    #Crear un objeto Event ficticio simulando lo que Tkinter enviaría
    click_event = tk.Event()
    click_event.x = 60
    click_event.y = 60
    
    #Ejecutar el método que guarda el inicio del arrastre
    model.on_press(click_event)
    
    #Simular el arrastre del ratón a una nueva posición (80, 90)
    drag_event = tk.Event()
    drag_event.x = 80  # El ratón se movió +20 en X (80 - 60)
    drag_event.y = 90  # El ratón se movió +30 en Y (90 - 60)
    
    #Ejecutar el método que mueve la imagen en el canvas
    model.on_drag(drag_event)
    
    #Comprbar los resultados
    #Verificar que los datos de arrastre se actualizaron a la última posición
    assert model.drag_data["x"] == 80
    assert model.drag_data["y"] == 90
    
    #Verificar las coordenadas actuales del objeto en el canvas
    #canvas.coords() devuelve una lista con las coordenadas actuales del item
    coords = canvas.coords(model.model_id)
    
    #Al usar anchor="nw", coords devuelve la esquina superior izquierda [x, y]
    #La posición inicial era (50, 50). Al moverse dx=20 y dy=30, debería ser (70, 80)
    assert coords[0] == 70
    assert coords[1] == 80