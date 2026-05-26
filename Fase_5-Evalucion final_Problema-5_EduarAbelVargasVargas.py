# Matriz con nombres y horas trabajadas 

empleados = [

    ["Carlos", 8, 9, 7, 10, 11],
    ["Maria", 6, 8, 11, 7, 4],
    ["Luis", 12, 7, 8, 5, 9],
    ["Sofia", 6, 8, 13, 5, 7],
    ["Pedro", 5, 8, 10, 9, 7],
]

# Funcion para clasificacion y clasificar horas 

def Clasificar_Horas(empleado):

    Nombre = empleado [0]
    Horas = empleado [1:] 
    Total = sum(Horas)

    if Total > 40:
     
     Clasificacion = "sobretiempo"

    else:
     
     Clasificacion = "horario estandar"
    return  Nombre, Total, Clasificacion

# Ver resultados 

print("REPORTE SEMANAL DE HORAS \n")

for empleado in empleados:
    Nombre, Total, Clasificacion = Clasificar_Horas(empleado)
    print(f"{Nombre}: {Total} horas - {Clasificacion}") 
    print("--------------------------------------------------")
