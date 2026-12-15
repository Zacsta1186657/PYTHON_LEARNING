from datetime import date
import json
import os

listadoTareas = []
visitas = 0

def registrar_visita():
    global visitas
    visitas += 1
    return visitas

def convert_string_to_int(valor):
    try:
        return int(valor)
    except (ValueError, TypeError):
        return None

def add_task(valor):
    
    if valor:

        IdTarea = registrar_visita()
        
        constTarea = {
            "Id": IdTarea,
            "Tarea" : valor,
            "Estado": False,
            "Fecha": date.today().strftime("%d/%m/%Y")
        }

        if os.path.exists("tareas.json"):
            with open("tareas.json" , "r") as archivo:
                listadoTareas = json.load(archivo)
        else:
            listadoTareas = []

        listadoTareas.append(constTarea)

        with open("tareas.json" , "w") as archivo:
            json.dump(listadoTareas, archivo, indent=4)

        return print("La tarea a sido agregada")
    else:
        return print("Es necesario ingresar un valor en el titulo")

def list_task():

    listTareasFormato = []

    if len(listadoTareas) <= 0:
        listTareasFormato.append("No existe ninguna tarea a listar")
    else:      
        for i in listadoTareas:
            if(i["Estado"]):
                listTareasFormato.append(f"[✓] {i["Id"]} - {i["Tarea"]} - ({i["Fecha"]})")
            else:
                listTareasFormato.append(f"[X] {i["Id"]} - {i["Tarea"]} - ({i["Fecha"]})")

    return listTareasFormato

def complete_task(valor):
    idTarea = convert_string_to_int(valor)

    listTareasFormato = []

    if any(t['Id'] == idTarea for t in listadoTareas):
        for i in listadoTareas:
            if i['Id'] == idTarea:
                i["Estado"] = True
                listTareasFormato.append("------------- La tarea a sido completada -------------")
                listTareasFormato.append(f"[✓] {i["Id"]} - {i["Tarea"]} - ({i["Fecha"]})")     
    else:
        listTareasFormato.append("No existe ese Id a modificar en el listado")    

    return listTareasFormato

def delete_task(valor):

    listTareasFormato = []

    idTarea = convert_string_to_int(valor)

    if any(t['Id'] == idTarea for t in listadoTareas):
        listadoTareas[:] = [t for t in listadoTareas if t['Id'] != idTarea]
        listTareasFormato.append("Numero de listado " + str(idTarea) + " fue eliminado")       
        listTareasFormato.append("-----------------------------------------------")
    else:
        listTareasFormato.append("-----------------------------------------------")
        listTareasFormato.append("Esta tarea que quieres `Eliminar` no existe")
        listTareasFormato.append("-----------------------------------------------")

    return listTareasFormato

while True:

    print("------------------")
    print("Programa de Tareas")
    print("------------------")
    print("1.Agregar una tarea")
    print("2.Ver todas las tareas")
    print("3.Marcar una tarea como completada")
    print("4.Eliminar una tarea")
    print("5.Salir")
    print("------------------")

    contenido = input("¿Que numero eligira? : ")

    try:

            numero = convert_string_to_int(contenido)
  
            if numero == 1:

                tarea = input("Ingrese la tarea que tenia planeada : ").strip()
            
                add_task(tarea)
                
            elif numero == 2:

                print("----------LISTADO DE TAREAS----------")
                resultado1 = list_task()
                for i in resultado1:
                    print(i)
                print("-------------------------------------")

            elif numero == 3:

                idTarea = input("Que Id de que tarea quieres darle estado Completado? : " ).strip()

                resultado2 = complete_task(idTarea)

                for i in resultado2:
                    print(i)
                print("------------------------------------------------------")
                
            elif numero == 4:
            
                idTarea = input("Ingresa el id de la tarea al eliminar : " ).strip()

                resultado3 = delete_task(idTarea)

                for i in resultado3:
                    print(i)
                
            elif numero == 5:
                break
            elif numero == None:
                print("No se debe ingresar texto solo numeros")
            else:
                print("Debes de ingresar valores como 1,2,3,4 y 5")
           
    except:
        print("No se permite ingresar text solo numeros")