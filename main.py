from fastapi import FastAPI, Request
from datetime import datetime

app = FastAPI()

# Lista para guardar los últimos datos recibidos (en memoria)
datos_recibidos = []

@app.get("/")
def inicio():
    return {"mensaje": "Servidor Armadillo 2.0 en linea"}

@app.post("/data")
async def recibir_datos(request: Request):
    # Recibimos el JSON del ESP32
    json_data = await request.json()
    
    # Le agregamos una estampa de tiempo del servidor
    json_data["recibido_en"] = datetime.now().strftime("%H:%M:%S")
    
    # Guardamos en nuestra lista
    datos_recibidos.append(json_data)
    
    # Imprimimos en la terminal de la PC para ver que llegó
    print(f"--- NUEVO DATO RECIBIDO ---")
    print(json_data)
    
    return {"status": "ok", "mensaje": "Datos guardados en Tenango"}

@app.get("/ver")
def ver_datos():
    # Esta ruta sirve para que tú veas desde el navegador lo que ha llegado
    return datos_recibidos