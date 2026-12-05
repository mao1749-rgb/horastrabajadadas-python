def calcularJornada(fila_recurso):
    suma_horas = 0
    for indice_dia in range(1,len(fila_recurso)):
        suma_horas = suma_horas + fila_recurso[indice_dia]

    if suma_horas > 40:
        clasificacion="sobretiempo"
    else:
        clasificacion="horario estandar"
    return suma_horas, clasificacion
def mostrar_reporte(matriz_equipo):

    print("_______________________________________________")
    print("     Reporte semanal de horas y su jornada     ")
    print("_______________________________________________")    

    for recurso in matriz_equipo:
        nombre=recurso[0]
        total_horas, estado_jornada = calcularJornada(recurso)
        print(f"Recurso: {nombre:<12}  | Total horas: {total_horas:<4} | Clasificación: {estado_jornada}")   
    print("_______________________________________________")

def main():  
    matriz_horas = [
       ["Juan", 8, 8, 8, 8, 8],
        ["Maria", 10, 10, 10, 10, 10],
        ["Pedro", 9, 9, 9, 9, 9],
        ["Ana", 7, 7, 7, 7, 7]
    ]

    mostrar_reporte(matriz_horas)

if __name__ == "__main__":
    main()  
