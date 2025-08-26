#Registro de tareas
def registrar_tarea(nombre, descripcion="", prioridad, estado="pendiente"): 
    tarea = {
        "nombre": nombre,
        "descripcion": descripcion,
        "prioridad": prioridad,
        "estado": estado
    }
    return tarea

def listar_tareas(tareas): 
    for idx, tarea in enumerate(tareas, start=1):
        print(f"{idx}. {tarea['nombre']} - {tarea['descripcion']} - Prioridad: {tarea['prioridad']} - Estado: {tarea['estado']}")
        
        
#Importar cargar_tareas y guardar_tareas desde base.py