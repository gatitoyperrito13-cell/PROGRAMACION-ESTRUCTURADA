import mysql.connector

def borrarPantalla():
    print("\033c")
    
def esperarTecla():
    input("... ¡Oprima cualquier tecla para continuar! ...")
    
def terminar():
    input(".... :::: !GRACIAS POR UTILIZAR NUESTRO SISTEMA, \n vuelva pronto! ::::.... ")
    
def opcionInvalida():
    input("\n\t .... ¡Opcion invalidad oprima cualquier tecla para continuar !....")

def accionExitosa():
    input("\n\t...¡Accion Realizada con Exito!...")
    
def accionFallida():
    input("\n\t...¡La accion no pudo ser realizada con exito!...")

def conectar():
    try:
        conexion=mysql.connector.connect(
            host="127.0.0.1", 
            user="root", 
            password="", 
            database="bd_peliculas_v1")
        return conexion
    except:
        borrarPantalla()
        input("...¡Por el momento no es posible establecer conexion entre el sistema o applicacion y la base de datos, por favor intentelo mas tarde!... ")
        return None