import ollama
import os
import time

# --- CONFIGURACIÓN DE LA MATRIZ ---
# Agregá o quitá modelos según lo que tengas en tu RTX 5070
MODELOS_A_PROBAR = ["qwen2.5:14b", "llama3"] 

CONFIGURACIONES = [
    {"nombre": "1_Baseline_T00_P05", "temp": 0.0, "top_p": 0.5},
    {"nombre": "2_Enfocado_T03_P01", "temp": 0.3, "top_p": 0.1},
    {"nombre": "3_Estandar_T03_P05", "temp": 0.3, "top_p": 0.5},
    {"nombre": "4_Riesgo_T05_P01", "temp": 0.5, "top_p": 0.1},
    {"nombre": "5_Creativo_T07_P01", "temp": 0.7, "top_p": 0.1},
    {"nombre": "6_Desastre_T07_P09", "temp": 0.7, "top_p": 0.9}
]

ARCHIVO_PRUEBA = "ocr_bruto.txt"
CARPETA_RESULTADOS = "./resultados_benchmark"

system_prompt = r"""Eres un procesador de texto automatizado. Tu única función es la reconstrucción técnica de texto extraído por OCR.
El trabajo debe ser conservador. Une letras separadas por espacios incorrectos y corrige la puntuación, pero tienes prohibido interpretar, deducir información faltante o agregar palabras de contexto.

EJEMPLOS:
Original: <1 /xinir del 22-9-HO.
Correcto: a partir del 22-9-80.

Original: 893. .{" I'iso.
Correcto: 893. 3er Piso.

Original: P E R O N
Correcto: PERÓN"""

def correr_benchmark():
    if not os.path.exists(CARPETA_RESULTADOS):
        os.makedirs(CARPETA_RESULTADOS)
        
    with open(ARCHIVO_PRUEBA, 'r', encoding='utf-8') as f:
        texto_prueba = f.read()

    print("🚀 Iniciando Benchmark de Inferencia Local...")
    
    for modelo in MODELOS_A_PROBAR:
        print(f"\nCargando modelo: {modelo}")
        
        for config in CONFIGURACIONES:
            print(f"  -> Probando perfil: {config['nombre']} (Temp: {config['temp']}, Top_P: {config['top_p']})")
            
            inicio = time.time()
            try:
                respuesta = ollama.chat(model=modelo, messages=[
                    {'role': 'system', 'content': system_prompt},
                    {'role': 'user', 'content': f"Corrige este fragmento:\n\n{texto_prueba}"}
                ], options={
                    'temperature': config['temp'],
                    'top_p': config['top_p'],
                    'num_predict': 1500
                })
                
                texto_limpio = respuesta['message']['content']
                tiempo_total = time.time() - inicio
                
                # Guardar resultado
                nombre_archivo = f"{modelo.replace(':', '_')}_{config['nombre']}.txt"
                ruta_salida = os.path.join(CARPETA_RESULTADOS, nombre_archivo)
                
                with open(ruta_salida, 'w', encoding='utf-8') as f:
                    f.write(f"--- TIEMPO DE INFERENCIA: {tiempo_total:.2f} segundos ---\n\n")
                    f.write(texto_limpio)
                    
            except Exception as e:
                print(f"  ❌ Error con {modelo} en {config['nombre']}: {e}")

if __name__ == "__main__":
    correr_benchmark()
    print("\n✅ Benchmark finalizado. Revisa la carpeta de resultados.")
