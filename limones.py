import cv2
import math
import numpy as np

# Lista para almacenar los valores de los cuadros
limones = []
datos_limones = []

# Lista de clases
clases = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]


# Función para calcular la distancia entre dos puntos
def distancia(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

# Función para obtener los valores RGB en un radio predefinido y calcular el promedio
def obtener_promedio(event, x, y, flags, param):
    global ventana
    global limones

    if event == cv2.EVENT_LBUTTONDOWN:  # Se ejecuta cuando se hace clic izquierdo en la ventana
        radio_seleccionado = 10  # Define el radio en píxeles
        radio_actual = radio_seleccionado  # Almacena el valor actual para dibujarlo

        # Inicializa listas para los componentes R, G y B
        r_valores = []
        g_valores = []
        b_valores = []

        # Itera a través de los píxeles dentro del radio
        for i in range(ventana.shape[0]):
            for j in range(ventana.shape[1]):
                if distancia(i, j, y, x) <= radio_seleccionado:
                    b, g, r = ventana[i, j]
                    # Escala los valores R, G y B al rango 0-1
                    b_valores.append(b / 255.0)
                    g_valores.append(g / 255.0)
                    r_valores.append(r / 255.0)

        # Calcula el promedio de los componentes R, G y B
        promedio_r = np.mean(r_valores)
        promedio_g = np.mean(g_valores)
        promedio_b = np.mean(b_valores)

        # Muestra el promedio de los valores RGB en la consola
        print(f"Promedio RGB dentro del radio en ({x}, {y}), r={radio_actual}: R={promedio_r}, G={promedio_g}, B={promedio_b}")

        # Almacena el promedio de los valores RGB en la lista cajas
        limones.append([promedio_r, promedio_g, promedio_b])

def obtener_promedio_cla(event, x, y, flags, param):
    global ventana
    global limones

    if event == cv2.EVENT_LBUTTONDOWN:  # Se ejecuta cuando se hace clic izquierdo en la ventana
        radio_seleccionado = 40  # Define el radio en píxeles
        radio_actual = radio_seleccionado  # Almacena el valor actual para dibujarlo

        # Inicializa listas para los componentes R, G y B
        r_valores = []
        g_valores = []
        b_valores = []

        # Itera a través de los píxeles dentro del radio
        for i in range(ventana.shape[0]):
            for j in range(ventana.shape[1]):
                if distancia(i, j, y, x) <= radio_seleccionado:
                    b, g, r = ventana[i, j]
                    # Escala los valores R, G y B al rango 0-1
                    b_valores.append(b / 255.0)
                    g_valores.append(g / 255.0)
                    r_valores.append(r / 255.0)

        # Convierte las listas a numpy arrays para calcular el promedio
        b_valores = np.array(b_valores)
        g_valores = np.array(g_valores)
        r_valores = np.array(r_valores)

        # Calcula el promedio de los componentes R, G y B
        promedio_rr = np.mean(r_valores)
        promedio_gg = np.mean(g_valores)
        promedio_bb = np.mean(b_valores)

        # Muestra el promedio de los valores RGB en la consola
        print(f"Promedio RGB dentro del radio en ({x}, {y}), r={radio_actual}: R={promedio_rr}, G={promedio_gg}, B={promedio_bb}")

        # Almacena el promedio de los valores RGB en la lista cajas
        datos_limones.append([promedio_rr, promedio_gg, promedio_bb])

# Inicializa la cámara
captura = cv2.VideoCapture(1)  # 1 para la segunda cámara (puedes cambiarlo a 0 para la cámara predeterminada)

# Crea una ventana para mostrar la transmisión de la cámara
cv2.namedWindow('Camara')

# Configura la función de manejo de eventos del mouse
cv2.setMouseCallback('Camara', obtener_promedio)

# Función para capturar fotogramas de la cámara
def usar_camara(camara1):
    global ventana
    global captura

    captura = cv2.VideoCapture(1)

    if not captura.isOpened():
        print("Error al inicializar la cámara.")
        return

    while True:
        ret, ventana = captura.read()  # Captura un fotograma de la cámara

        if not ret:
            break

        # Muestra el fotograma en la ventana
        cv2.imshow(camara1, ventana)

        # Sale del bucle si se presiona la tecla 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Cierra la ventana
    captura.release()
    cv2.destroyAllWindows()

# Función de activación del perceptrón
def activacion(pesos_limones, x, b_limones):
    z = pesos_limones * np.array(x)

    if z.sum() + b_limones > 0:
        return 1
    else:
        return 0

# Función para entrenar el perceptrón
def entrenar_perceptron():
    global limones  # Accede a la variable global cajas
    global pesos_limones  # Accede a la variable global pesos
    global b_limones  # Accede a la variable global b
    global error_total
    usar_camara("Camara")

    # Pesos iniciales aleatorios
    pesos_limones = np.random.uniform(-1, 1, size=3)
    b_limones = np.random.uniform(-1, 1)
    tasa_aprendizaje = 0.01
    epocas = 200
    archivo_txt = open('limones.txt','w')

    for epoca in range(epocas):
        error_total = 0
        for i in range(len(limones)):
            prediccion = activacion(pesos_limones, limones[i], b_limones)
            error = clases[i] - prediccion
            error_total += error ** 2

            pesos_limones[0] += tasa_aprendizaje * limones[i][0] * error
            pesos_limones[1] += tasa_aprendizaje * limones[i][1] * error
            pesos_limones[2] += tasa_aprendizaje * limones[i][2] * error
            b_limones += tasa_aprendizaje * error
        archivo_txt.write(f"Epoca-{epoca}: {error_total} ; W1:{pesos_limones[0]} ; W2:{pesos_limones[1]} ; W3:{pesos_limones[2]} ; Bias:{b_limones}\n")
        print(f"Epoca-{epoca}: {error_total} ; W1:{pesos_limones[0]} ; W2:{pesos_limones[1]} ; W3:{pesos_limones[2]} ; Bias:{b_limones}")
    archivo_txt.close()

import serial, time 

def enviar(decision):
    try:
        # Inicializa la comunicación serie
        puerto_serie = serial.Serial('COM4', 9600)  # Reemplaza 'COMx' con el puerto correcto
        puerto_serie.write(str(decision).encode())  # Envía la decisión como un string codificado
        puerto_serie.close()  # Cierra la comunicación serie

        print("Decisión enviada al ESP32:", decision)
    except Exception as e:
        print("Error al enviar la decisión al ESP32:", str(e))

# Función para clasificar frutas
def clasificar_fruta():
    global limones  # Accede a la variable global cajas
    global pesos_limones  # Accede a la variable global pesos
    global b_limones # Accede a la variable global b
    global result
    result = 0

    # Crear una nueva ventana
    cv2.namedWindow('Clasificar Fruta')
    cv2.setMouseCallback('Clasificar Fruta', obtener_promedio_cla)

    usar_camara('Clasificar Fruta')  # Llama a usar_camara con el nombre de la ventana
    result = activacion(pesos_limones, datos_limones[-1], b_limones)
    print("Último dato:", datos_limones[-1])
    print("Decisión:", result)
    enviar(result)
