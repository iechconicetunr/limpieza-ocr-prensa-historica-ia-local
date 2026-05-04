# De la Página a la Bolsa de Palabras: Protocolo de Inferencia Local Aséptica para la Reducción de Ruido OCR en Prensa Histórica

**Autor:** Vicente Tuset Mayoral 
**Institución:** IECH (CONICET / UNR) - Laboratorio de Humanidades Digitales (LHD)

## 1. El Problema Metodológico en las Humanidades Digitales
La aplicación de técnicas de lectura distante (*Distant Reading*) y macroanálisis estadístico sobre colecciones de prensa histórica enfrenta un cuello de botella crítico: la calidad del Reconocimiento Óptico de Caracteres (OCR). 

El ruido tipográfico (kerning agresivo, saltos de columna rotos, caracteres anómalos) destruye la integridad léxica del corpus. Al someter este texto a herramientas de minería basadas en frecuencias (como Voyant Tools), la fiabilidad estadística se desploma, invalidando cualquier modelado de temas (*Topic Modeling*).

## 2. El Peligro de los Modelos de Lenguaje (LLMs) Comerciales
La práctica habitual de limpiar texto sucio mediante LLMs comerciales a través de APIs presenta dos peligros para el rigor filológico:
*   **"Iniciativa Semántica" y Alucinaciones:** Los modelos comerciales están entrenados para generar textos fluidos. Ante un OCR incomprensible, tienden a deducir o inventar palabras para dar sentido a la oración, alterando el documento histórico original.
*   **Soberanía Tecnológica:** Ceder el procesamiento de archivos patrimoniales a servidores extranjeros compromete la autonomía investigativa y genera dependencias presupuestarias insostenibles para las instituciones públicas del Sur Global.

## 3. Metodología Propuesta: El Protocolo Aséptico Local
Este repositorio propone un flujo de trabajo agéntico y local, utilizando modelos de código abierto ejecutados en hardware de consumo (GPU RTX 5070 de 12GB VRAM). 

La intervención metodológica central consiste en constreñir al LLM mediante un *System Prompt* altamente restrictivo y una configuración paramétrica extrema:
*   **Temperatura 0.0:** Fuerza un comportamiento determinista, recuperando la cadena de caracteres más probable y bloqueando saltos creativos.
*   **Top_P 0.5 (o inferior):** Restringe drásticamente el vocabulario disponible, funcionando como un filtro estricto contra alucinaciones.

El objetivo no es la reconstrucción estructural de la revista, sino la generación de una **"Bolsa de Palabras" (*Bag of Words*)** morfológicamente coherente, bajo una regla estricta: *"Ante la duda insalvable, es preferible conservar la basura del OCR antes que inventar"*.

## 4. Validación Empírica (Stress Test)
Para medir la eficacia del protocolo, se evaluó el sistema contra un *Ground Truth* manual de la revista *Cabildo* (1974), incluyendo deliberadamente fragmentos catastróficos de OCR (títulos con espaciado anómalo y rotura de columnas). 

**Resultados del Benchmark (Métricas de Error):**
*   **OCR Original (Bruto):** WER: 21.04% | CER: 5.86%
*   **Llama 3 8B (Mejor Perfil - Temp 0.7, Top_P 0.1):** WER: 15.67% | CER: 4.15%
*   **Qwen 2.5 14B (Perfil Aséptico - Temp 0.0, Top_P 0.5):** WER: **8.66%** | CER: **1.82%**
*   *Nota de control:* Forzar a Qwen 14B a comportarse como un LLM comercial estándar (Temp 0.7, Top_P 0.9) disparó el error al 11.94%, demostrando empíricamente el peligro de las configuraciones por defecto.

**Conclusión:** El protocolo local aséptico con Qwen 2.5 logró **eliminar casi el 60% del ruido léxico del documento** (bajando el Error de Palabras del 21% al 8.6%). La inspección cualitativa demostró la capacidad del modelo para zurcir tipografías dispersas sin caer en invenciones semánticas.

## 5. Viabilidad Económica y Eficiencia Técnica
El procesamiento de la colección completa (73 archivos, 948.2 MB) insumió un tiempo total de **14 horas de ejecución continua** (desde las 10:12h hasta las 00:11h). 
Si bien el rendimiento nominal observado es de **5.6 segundos por bloque de texto**, el tiempo total de producción institucional incluye el overhead de gestión de archivos, carga de contextos en VRAM y variabilidad en la densidad léxica de los documentos. En resumen: una jornada de trabajo de hardware permite limpiar un volumen de prensa equivalente a un año de publicación de una revista mensual de alta densidad.
