import os
import ollama

def dividir_en_fragmentos(texto, max_caracteres=1500):
    """
    Divide el texto en bloques basados en los saltos de línea (párrafos)
    para no cortar palabras o frases por la mitad.
    """
    parrafos = texto.split('\n')
    fragmentos = []
    fragmento_actual = ""

    for parrafo in parrafos:
        if len(fragmento_actual) + len(parrafo) > max_caracteres:
            if fragmento_actual:
                fragmentos.append(fragmento_actual.strip())
            fragmento_actual = parrafo + "\n"
        else:
            fragmento_actual += parrafo + "\n"
            
    if fragmento_actual:
        fragmentos.append(fragmento_actual.strip())
        
    return fragmentos

def corregir_con_ia(texto_sucio, modelo="qwen2.5:14b"):
    # Utilizamos el prompt de la Versión 2: restrictivo y puramente técnico.
    system_prompt = r"""Eres un procesador de texto automatizado. Tu única función es la reconstrucción técnica de texto extraído por OCR.
El trabajo debe ser estrictamente conservador y aséptico. Tienes prohibido interpretar, deducir información faltante o agregar palabras para que el texto "suene mejor".

REGLAS:
1. Si un error no es visualmente evidente, conserva la basura original. Es preferible mantener texto incomprensible antes que inventar palabras.
2. JAMÁS agregues palabras de contexto (como "Teléfono:", "excepto", "lugar") si no están en el original.

EJEMPLOS DE COMPORTAMIENTO ESPERADO:

Original: <1 /xinir del 22-9-HO.
Correcto: a partir del 22-9-80.
(NUNCA inventar "excepto del 22-9-80")

Original: \ueslra Señora de Lu Merced.
Correcto: Nuestra Señora de La Merced.
(NUNCA inventar "Lourdes" si dice "Lu Merced")

Original: 893. .{" I'iso.
Correcto: 893. 3er Piso.

Original: .103-3389 lite IH a 21).
Correcto: 393-3389 (de 18 a 21).

Ahora, procesa asépticamente el siguiente texto."""

    respuesta = ollama.chat(model=modelo, messages=[
        {
            'role': 'system',
            'content': system_prompt
        },
        {
            'role': 'user',
            'content': f"Corrige el siguiente fragmento de OCR:\n\n{texto_sucio}"
        }
    ], options={
        'temperature': 0.0, # Determinismo máximo
        'top_p': 0.5,       # Recorte del vocabulario para evitar creatividad
        'num_predict': 1500 # Margen amplio para la respuesta
    })
    
    return respuesta['message']['content']

def procesar_corpus(dir_entrada, dir_salida):
    if not os.path.exists(dir_salida):
        os.makedirs(dir_salida)

    archivos = [f for f in os.listdir(dir_entrada) if f.endswith('.txt') and not f.endswith('_limpio.txt')]
    print(f"🤖 Iniciando corrección IA aséptica con Qwen 2.5 (14B). Archivos a procesar: {len(archivos)}\n")

    for archivo in archivos:
        ruta_in = os.path.join(dir_entrada, archivo)
        ruta_out = os.path.join(dir_salida, f"{os.path.splitext(archivo)[0]}_limpio.txt")
        
        print(f"📖 Leyendo: {archivo}...")
        
        with open(ruta_in, 'r', encoding='utf-8') as f:
            texto_completo = f.read()
            
        fragmentos = dividir_en_fragmentos(texto_completo)
        texto_corregido_final = ""
        
        print(f"   Dividido en {len(fragmentos)} bloques. Iniciando inferencia...")
        
        for i, chunk in enumerate(fragmentos):
            try:
                chunk_limpio = corregir_con_ia(chunk)
                texto_corregido_final += chunk_limpio + "\n\n"
            except Exception as e:
                print(f"   ❌ Error en bloque {i+1}: {e}")
                # En caso de error, conservamos el original para no perder el fragmento
                texto_corregido_final += chunk + "\n\n" 
                
        with open(ruta_out, 'w', encoding='utf-8') as f:
            f.write(texto_corregido_final.strip())
            
        print(f"✅ Terminado y guardado en: {ruta_out}\n")

if __name__ == "__main__":
    # Asegurate de tener las carpetas creadas en el mismo directorio del script
    DIR_ENTRADA = "./bolsas_texto"
    DIR_SALIDA = "./bolsas_corregidas"
    
    procesar_corpus(DIR_ENTRADA, DIR_SALIDA)
    print("\n🚀 ¡Proceso finalizado!")
