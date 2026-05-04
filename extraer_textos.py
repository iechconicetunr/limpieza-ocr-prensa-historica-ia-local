import os
import re
import fitz  # PyMuPDF

def limpiar_texto(texto):
    """
    Realiza una limpieza básica del texto extraído por OCR para 
    facilitar el trabajo de la IA y de Voyant Tools.
    """
    # 1. Unir palabras cortadas por guiones al final de la línea
    # Busca un guión seguido de un salto de línea y posibles espacios, y los elimina.
    texto = re.sub(r'-\n\s*', '', texto)
    
    # 2. Reemplazar múltiples saltos de línea consecutivos por uno solo
    texto = re.sub(r'\n{2,}', '\n', texto)
    
    # 3. Eliminar espacios múltiples innecesarios
    texto = re.sub(r' +', ' ', texto)
    
    return texto

def procesar_pdfs(directorio_entrada, directorio_salida):
    # Crear la carpeta de salida si no existe
    if not os.path.exists(directorio_salida):
        os.makedirs(directorio_salida)

    # Listar todos los PDFs en la carpeta de entrada
    archivos_pdf = [f for f in os.listdir(directorio_entrada) if f.lower().endswith('.pdf')]
    
    print(f"🔍 Encontrados {len(archivos_pdf)} archivos PDF para procesar.\n")

    for archivo in archivos_pdf:
        ruta_pdf = os.path.join(directorio_entrada, archivo)
        nombre_base = os.path.splitext(archivo)[0] # Obtiene el nombre sin el ".pdf"
        ruta_txt = os.path.join(directorio_salida, f"{nombre_base}.txt")

        print(f"📄 Procesando: {archivo}...")
        
        texto_completo = ""
        try:
            # Abrir el PDF con PyMuPDF
            doc = fitz.open(ruta_pdf)
            for num_pagina, pagina in enumerate(doc):
                # Extraer el texto de la página en formato plano
                texto_pagina = pagina.get_text("text")
                texto_completo += texto_pagina + "\n"
            
            doc.close()

            # Pasar el texto por nuestra función de limpieza
            texto_limpio = limpiar_texto(texto_completo)

            # Guardar el resultado en la "bolsa" .txt
            with open(ruta_txt, 'w', encoding='utf-8') as f:
                f.write(texto_limpio)
                
            print(f"  ✅ Guardado como: {nombre_base}.txt")

        except Exception as e:
            print(f"  ❌ Error al procesar {archivo}: {e}")

if __name__ == "__main__":
    # --- CONFIGURACIÓN DE CARPETAS ---
    # Colocá tus 60 PDFs (o las muestras) en esta carpeta:
    CARPETA_PDFS = "./pdfs_originales" 
    
    # Aquí se guardarán los .txt resultantes:
    CARPETA_TXTS = "./bolsas_texto"    

    # Ejecutar el proceso
    procesar_pdfs(CARPETA_PDFS, CARPETA_TXTS)
    print("\n🚀 ¡Proceso de extracción finalizado!")
