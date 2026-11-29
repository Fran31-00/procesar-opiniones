import csv
import spacy
from pysentimiento import create_analyzer

# 1 - Cargar el CVS, verificar que no haya datos vacios y mostrar cuantos comentarios hay
# por cada area y por cada polaridad. Calcular el promedio de palabras por comentario

estadisticas = {
    "Docencia": 0,
    "Plataforma Virtual": 0,
    "Infraestructura": 0,
    "Atencion Administrativa": 0,
    "Biblioteca": 0,
    "Negativa": 0,
    "Neutra": 0,
    "Positiva": 0,
    "Palabras": 0,
    "Palabras promedio": 0
}

lista_datos = list()

with open("dataset_opiniones.csv", "r") as archivo:
    datos = csv.reader(archivo)
    for fila in datos:
        #Saltar primera fila
        if (fila[0] == 'id'):
                continue

        #Agregar a lista global para uso posterior
        lista_datos.append(fila)
        
        #terminar el programa si hay un dato vacio
        if (fila[0:4] == ""):
            print(f"Dato vacio en fila {fila[0]}")
            quit()

        #Sumar a area
        match fila[1]:
            case "Docencia":
                estadisticas["Docencia"] += 1
            case "Plataforma Virtual":
                estadisticas["Plataforma Virtual"] += 1
            case "Infraestructura":
                estadisticas["Infraestructura"] += 1
            case "Atención Administrativa":
                estadisticas["Atencion Administrativa"] += 1
            case "Biblioteca":
                estadisticas["Biblioteca"] += 1

        #Sumar a polaridad
        match fila[3]:
            case "Negativa":
                estadisticas["Negativa"] += 1
            case "Neutra":
                estadisticas["Neutra"] += 1
            case "Positiva":
                estadisticas["Positiva"] += 1

        #Sumar a palabras totales
        estadisticas["Palabras"] += fila[2].count(" ") + 1

    estadisticas["Palabras promedio"] = estadisticas["Palabras"]/60

    print (estadisticas)

# 2 - Convertir los textos a minusculas y eliminar signos de puntuacion, enlaces
# web y palabras vacias (stopwords en espanol). Aplicar lematizacion y mostrar una tabla 
# comparando 5 comentarios originales con su version limpia

comentarios_procesados = list()
stopwords = list()
puntuacion = ['.', ',', ';', ': ', '\'', '\"', '(', ')', '{', '}', '[', ']', '¿', '?', '¡', '!', '-']

#Cargar stopwords desde archivo
with open("stopwords-es.txt", encoding="utf-8") as archivo:
    str_stopwords = archivo.read()
    stopwords = str_stopwords.splitlines()

#Cargar modelo de NLP
nlp = spacy.load("es_core_news_sm")

for fila in lista_datos:
    #Convertir a minusculas
    fila[2] = fila[2].lower()

    #Eliminar signos de puntuacion
    for signo in puntuacion:
        if (signo in fila[2]):
            fila[2] = fila[2].replace(signo, "")

    #Eliminar stopwords
    texto_dividido = fila[2].split(" ")
    palabras_sobrantes = list()

    for palabra in texto_dividido:
        if ((palabra not in stopwords) and ("http:" not in palabra)):
            palabras_sobrantes.append(palabra)
    
    texto_reducido = " ".join(palabras_sobrantes)
    #print (texto_reducido)

    #lematizacion
    doc = nlp(texto_reducido)

    lemas = list()
    for token in doc:
        lemas.append(token.lemma_)

    texto_limpio = " ".join(lemas)

    #print (" - " + texto_limpio)
    comentarios_procesados.append(texto_limpio)

print (comentarios_procesados)

#with open("dataset_opiniones_resultado.csv", "w") as archivo:
#    datos = csv.writer(archivo)


# Aplica una libreria o diccionario de sentimiento en español para calcular automaticamente si
# cada comentario es positivo, negativo o neutro. Comparar el resultado con la columna 
# polaridad_referencia del CSV

analizador = create_analyzer(task="sentiment", lang="es")

for i, comentario in enumerate (comentarios_procesados):
    resultado = analizador.predict(comentario).output
    print (f"{comentario} - {resultado} ({lista_datos[i][3]})")