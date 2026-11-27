import csv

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

datos = list()

with open("dataset_opiniones.csv", "r") as archivo:
    datos = csv.reader(archivo)
    for fila in datos:
        #Saltar primera fila
        if (fila[0] == 'id'):
                continue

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
