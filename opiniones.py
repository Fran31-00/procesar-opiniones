import csv, copy
import spacy
from pysentimiento import create_analyzer
from sklearn.feature_extraction.text import TfidfVectorizer
import matplotlib.pyplot as plt
from rich.console import Console
from rich.table import Table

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

with open("dataset_opiniones.csv", "r", encoding="utf-8") as archivo:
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

# 2 - Convertir los textos a minusculas y eliminar signos de puntuacion, numeros, enlaces
# web y palabras vacias (stopwords en espanol). Aplicar lematizacion y mostrar una tabla 
# comparando 5 comentarios originales con su version limpia

respaldo_original = copy.deepcopy(lista_datos)
comentarios_procesados = list()
stopwords = list()
eliminar = ['.', ',', ';', ':', '\'', '\"', '(', ')', '{', '}', '[', ']', '¿', '?', '¡', '!', '-',
            '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

#Cargar stopwords desde archivo
with open("stopwords-es.txt", encoding="utf-8") as archivo:
    str_stopwords = archivo.read()
    stopwords = str_stopwords.splitlines()

#Cargar modelo de NLP
nlp = spacy.load("es_core_news_sm")

for fila in lista_datos:
    #Convertir a minusculas
    fila[2] = fila[2].lower()

    #Eliminar signos de puntuacion y numeros
    for caracter in eliminar:
        if (caracter in fila[2]):
            fila[2] = fila[2].replace(caracter, "")

    #Eliminar stopwords
    texto_dividido = fila[2].split()
    palabras_sobrantes = list()

    for palabra in texto_dividido:
        if ((palabra not in stopwords) and ("http" not in palabra)):
            palabras_sobrantes.append(palabra)
    
    texto_reducido = " ".join(palabras_sobrantes)

    #lematizacion
    doc = nlp(texto_reducido)

    lemas = list()
    for token in doc:
        lemas.append(token.lemma_)

    texto_limpio = " ".join(lemas)

    #print (" - " + texto_limpio)
    comentarios_procesados.append(texto_limpio)
    fila[2] = texto_limpio

tabla = Table(title="Original vs. Limpio")
tabla.add_column("Original")
tabla.add_column("Limpio")

consola = Console()

for fila_o, fila_l in zip(respaldo_original, comentarios_procesados):
    tabla.add_row(fila_o[2], fila_l)
    if (fila_o[0] == "5"):
        break

consola.print(tabla)
# 3 - Convertir textos limpios a vectores TD-IDF, incluyend palabras sueltas y pares de
# palabras (ngram_range=(1,2)). Generar un grafico de barras con los 15 terminos o frases
# mas relevantes en los comentarios negativos y otro comparando las palabras mas
# frecuentes por area

if (input("Generar/actualizar graficas? (S/N):").lower().strip() == "s"):
    listas_categorizadas = {
        "Docencia": [],
        "Plataforma Virtual": [],
        "Infraestructura": [],
        "Atencion Administrativa": [],
        "Biblioteca": [],
        "Negativos": [],
    }

    #Categorizar datos una vez procesados los comentarios
    for fila in lista_datos:
        #Categorizar por area
        match fila[1]:
            case "Docencia":
                listas_categorizadas["Docencia"].append(fila[2])
            case "Plataforma Virtual":
                listas_categorizadas["Plataforma Virtual"].append(fila[2])
            case "Infraestructura":
                listas_categorizadas["Infraestructura"].append(fila[2])
            case "Atención Administrativa":
                listas_categorizadas["Atencion Administrativa"].append(fila[2])
            case "Biblioteca":
                listas_categorizadas["Biblioteca"].append(fila[2])

        #Categorizar comentarios negativos
        if (fila[3] == "Negativa"):
            listas_categorizadas["Negativos"].append(fila[2])


    for clave, lista in listas_categorizadas.items():
        #Convertir en vector TF-IDF
        vectorizador = TfidfVectorizer(ngram_range=(1, 2))
        x = vectorizador.fit_transform(listas_categorizadas[clave])

        terminos = vectorizador.get_feature_names_out()
        promedios = x.mean(axis=0).A1
        indices = promedios.argsort()[::-1][:15]


        #print (f"Terminos mas relevantes en comentarios de categoria \"{clave}\"")
        gr_terminos = []
        gr_valores = []
        for i in indices:
            gr_terminos.append(terminos[i])
            gr_valores.append(promedios[i])
            #print(f"{terminos[i]}: {promedios[i]:.4f}")

        if (clave == "Negativos"):
            plt.clf()

        #Ajusta y generar graficas
        plt.rcParams["font.size"] = '6'
        plt.rcParams["figure.autolayout"] = True
        plt.bar(gr_terminos, gr_valores, label=clave)
        plt.title("Relevancia de Terminos")
        if (clave == "Negativos"):
            plt.title(clave)
        plt.xlabel("Terminos")
        plt.ylabel("TF-IDF")
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout() #linea agregada por copilot
        plt.legend()
        plt.savefig(f"{clave}.png", bbox_inches="tight")

    print ("Graficas generadas \n")

# 4 - Aplica una libreria o diccionario de sentimiento en español para calcular automaticamente si
# cada comentario es positivo, negativo o neutro. Comparar el resultado con la columna 
# polaridad_referencia del CSV

analizador = create_analyzer(task="sentiment", lang="es")

for i, comentario in enumerate (comentarios_procesados):
    resultado = analizador.predict(comentario).output
    print (f"{i+1} - {resultado} (originalmente {lista_datos[i][3]}) - {comentario}")
    print (f"  Original: {respaldo_original[i][2]}\n")
