import funciones

def menuPrincipal():
    print("\n\t\t\t...::: M E N U   P R I N C I P A L :::... \n")
    opcion=input("\n\t 1.- Agregar \n\t" \
    " 2.- Borrar \n\t " \
    "3.- Modificar \n\t" \
    " 4.- Mostrar \n\t " \
    "5.- Buscar \n\t " \
    "6.- Limpiar \n\t " \
    "7.- Salir \n \t\t" \
    "Elige una Opcion: ").strip()
    return opcion

def agregarCaracteristicasPeliculas(pelis):
    print("\n\t\t\t...::: AGREGAR PELICULAS :::... \n")

    caracteristica=input("ingresa el nombre de la caracteristica: ").lower().strip()
    valor= input("ingresa el valor de la caracteristica: ").upper().strip()
    pelis[caracteristica]=valor
    funciones.accionExitosa()

def mostrarCaracteristicasPeliculas(pelis):
    print("\n\t\t\t...::: MOSTRAR CARACTERISTICAS PELICULAS :::... \n")
    if len(pelis)>0:
        for i in pelis:
           print(f"{i}={pelis[i]}")
    else:
        print("no hay caracteristicas de peliculas que eliminar, verifique")
    funciones.esperarTecla()
    
def limpiarCaracteristicasPeliculas(pelis):
    print("\n\t\t\t...::: BORRAR TODAS LAS PELICULAS :::... \n")
    opc=""
    while opc!="si" and opc!="no":
        opc=input("¿Estas seguro que deseas borrar TODAS las caracteristicas (Si/No)? ").lower().strip()
    if opc=="si":
        pelis=pelis.clear()
        funciones.accionExitosa()

def buscarCaracteristicasPeliculas(pelis):
    print("\n\t\t\t...::: BUSCAR UNA CARACTERISTICA DE LA PELICULA :::... \n")
    peli=input("Escribe las caracteristica de la pelicula a buscar: ").lower().strip()
    noencontre=True
    for i in pelis:
       if i==peli:
          print(f"la caracteristica es: {peli} y su valor es: {pelis[peli]}")
          funciones.accionExitosa()
          funciones.esperarTecla
          noencontre=False
    if noencontre:
        input("\n\t... ¡No existe la caracteristica de la pelicula a buscar, verifique! ...")

def borrarCaracteristicasPeliculas(pelis):
    print("\n\t\t\t...::: BORRAR CARACTERISTICAS DE LA PELICULA :::... \n")
    peli=input("Escribe la caracteristica pelicula: ").lower().strip()
    noencontre=True
    for i in pelis:
        if peli==i:
            noencontre=False
            opc=""
            while opc!="si" and opc!="no":
                opc=input("estas seguro que deseas borrar esta caracteristica de la pelicula (si/no) ")
            if opc=="si":
                caracteristica=peli
    if noencontre:
        input("\n\t.... No existe la caracteristica de la pelicula a buscar, verifique")
    else:
        pelis.pop(caracteristica) 
        funciones.accionExitosa()
        
def modificarCaracteristicasPeliculas(pelis):
    print("\n\t\t\t...::: MODIFICAR EL VALOR DE LA CARACTERISTICA DE LA PELICULA :::... \n")
    peli=input("Escribe la caracteristica de la pelicula: ").lower().strip()
    noencontre=True
    for i in pelis:
        if peli==i:
            noencontre=False
            print(f"la caracteristica a buscar es: {peli} y su valor actual es {pelis[peli]}")
            opc=""
            while opc!="si" and opc!="no":
                opc=input("estas seguro que deseas modificar el valor de esta caracteristica de la pelicula (si/no) ").lower().strip()
            if opc=="si":
               pelis[peli]=input("escribe el nuevo valor de esta caracteristica ").upper().strip()
               funciones.accionExitosa()
    if noencontre:
        input("\n\t.... No existe la caracteristica de la pelicula a buscar, verifique")

