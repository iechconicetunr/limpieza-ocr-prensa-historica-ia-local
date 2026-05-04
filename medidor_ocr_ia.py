import os
import re
import jiwer
import unicodedata

def normalizar_texto(texto):
    """
    Pasa el texto a minúsculas y elimina las tildes para una 
    comparación estrictamente léxica.
    """
    texto = texto.lower()
    texto = ''.join(c for c in unicodedata.normalize('NFD', texto)
                    if unicodedata.category(c) != 'Mn')
    texto = texto.replace('.', '').replace(',', '').replace(';', '').replace(':', '')
    return texto

def evaluar_carpeta(directorio):
    ruta_verdad = os.path.join(directorio, "ground_truth.txt")
    
    if not os.path.exists(ruta_verdad):
        print(f"❌ Error: No se encontró el archivo '{ruta_verdad}'.")
        print("Asegurate de haberlo copiado a la carpeta de resultados.")
        return
        
    with open(ruta_verdad, 'r', encoding='utf-8') as f:
        verdad = f.read().strip()
        
    verdad_norm = normalizar_texto(verdad)
    
    # Listar todos los txt excepto el ground_truth
    archivos = [f for f in os.listdir(directorio) if f.endswith('.txt') and f != "ground_truth.txt"]
    
    print(f"📊 EVALUACIÓN DE {len(archivos)} ARCHIVOS (GRID SEARCH) 📊\n")
    
    resultados = []
    
    for archivo in archivos:
        ruta_prueba = os.path.join(directorio, archivo)
        
        with open(ruta_prueba, 'r', encoding='utf-8') as f:
            prueba = f.read().strip()
            
        # Eliminar la cabecera de tiempo de inferencia para no falsear el WER
        prueba = re.sub(r'--- TIEMPO DE INFERENCIA:.*?---\n*', '', prueba)
            
        prueba_norm = normalizar_texto(prueba)

        # Calcular tasas de error
        cer = jiwer.cer(verdad_norm, prueba_norm)
        wer = jiwer.wer(verdad_norm, prueba_norm)
        
        resultados.append({
            'archivo': archivo,
            'wer': wer,
            'cer': cer
        })
        
    # Ordenar resultados poniendo al que tiene MENOR error de palabras (WER) arriba
    resultados.sort(key=lambda x: x['wer'])
    
    # Imprimir tabla
    print(f"{'PERFIL / ARCHIVO':<40} | {'WER (Palabras)':<15} | {'CER (Caracteres)':<15}")
    print("-" * 75)
    for res in resultados:
        print(f"{res['archivo']:<40} | {res['wer']:.2%}          | {res['cer']:.2%}")

if __name__ == "__main__":
    # Apuntá a la carpeta donde tenés los 12 archivos y el ground_truth.txt
    CARPETA_RESULTADOS = "./resultados_benchmark" 
    
    evaluar_carpeta(CARPETA_RESULTADOS)
