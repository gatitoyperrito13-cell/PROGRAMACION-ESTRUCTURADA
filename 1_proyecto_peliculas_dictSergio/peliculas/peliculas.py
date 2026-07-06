import funciones

def menuPrincipal():
    print("\n\t\t\t...::: M E N U   P R I N C I P A L :::... \n")
    opcion=input("\n\t 1.- Agregar \n\t 2.- Borrar \n\t 3.- Modificar \n\t 4.- Mostrar \n\t 5.- Buscar \n\t 6.- Limpiar \n\t 7.- Salir \n \t\tElige una Opcion: ").strip()
    return opcion

def agregarPeliculas(pelis, campos_obligatorios):
    print("\n\t\t\t...::: AGREGAR PELICULAS :::... \n")
    Nombre = input("Introduce el Nombre de la pelicula (ej. Toy Story): ").upper().strip()
    datos_nueva_peli = {}
    for campo in campos_obligatorios:
        valor = input(f"Introduce el/la {campo}: ").upper().strip()
        datos_nueva_peli[campo] = valor
    pelis[Nombre] = datos_nueva_peli
    funciones.accionExitosa()
    
def mostrarPeliculas(pelis,campos_obligatorios):
    print("\n\t\t\t...::: MOSTRAR PELICULAS :::... \n")
    if not pelis:
        print("\t\tNo hay películas registradas en el catálogo.")
        funciones.esperarTecla()
        return

    encabezado = f"\t\t{'NOMBRE':<20}"
    
    for campo in campos_obligatorios:
        encabezado += f"{campo:<15}"
        
    print(encabezado)
    print("\t\t" + "-" * (20 + len(campos_obligatorios) * 15)) #

    for pelicula, datos in pelis.items():
        fila = f"\t\t{pelicula:<20}"
        
        for campo in campos_obligatorios:
            valor = datos.get(campo, "N/A")
            fila += f"{valor:<15}"
            
        print(fila)
        
    funciones.esperarTecla()
    
def limpiarPeliculass(pelis):
    print("\n\t\t\t...::: BORRAR TODAS LAS PELICULAS :::... \n")
    opc=input("¿Estas seguro que deseas borrar TODAS las peliculas (Si/No)? ").lower().strip()
    while opc!="si" and opc!="no":
        opc=input("¿Estas seguro que deseas borrar TODAS las peliculas (Si/No)? ").lower().strip()
    if opc=="si":
        pelis=pelis.clear()
        funciones.accionExitosa()

def buscarPeliculas(pelis, campos_obligatorios):
    print("\n\t\t\t...::: BUSCAR PELÍCULA :::... \n")
    if not pelis:
        print("\t\tNo hay películas registradas en el catálogo.")
        funciones.accionExitosa()
        return

    peli_buscar = input("Introduce el nombre de la película que deseas buscar: ").upper().strip()
    
    if peli_buscar in pelis:
        print(f"\n\t🎬 ¡Película encontrada!\n")
        

        encabezado = f"\t\t{'NOMBRE':<20}"
        for campo in campos_obligatorios:
            encabezado += f"{campo:<15}"
            
        print(encabezado)
        print("\t\t" + "-" * (20 + len(campos_obligatorios) * 15)) 

        fila = f"\t\t{peli_buscar:<20}"
        datos = pelis[peli_buscar] 
        
        for campo in campos_obligatorios:
            valor = datos.get(campo, "N/A")
            fila += f"{valor:<15}"
            
        print(fila)
        print("\n")
        
        funciones.accionExitosa()
        
    else:
        print(f"\n\t... Lo sentimos, '{peli_buscar}' no está en el catálogo. ...")
        funciones.accionExitosa()

def borrarPeliculas(pelis):
    print("\n\t\t\t...::: BORRAR PELICULAS :::... \n")
    
    if not pelis:
        print("\t\tNo hay películas registradas en el catálogo.")
        funciones.accionExitosa()
        return

    print("\t\t--- Películas disponibles para borrar ---")
    nombres_peliculas = list(pelis.keys())
    for i in range(0, len(nombres_peliculas)):
        print(f"\t\t[{i+1}] {nombres_peliculas[i]}")
    print("\t\t-----------------------------------------\n")

    peli = input("Escribe el nombre de la película que deseas borrar: ").upper().strip()
    
    if peli in pelis:
        opc = input("¿Estas seguro que deseas borrar la pelicula (Si/No)? ").lower().strip()
        
        while opc != "si" and opc != "no":
            opc = input("¿Estas seguro que deseas borrar la pelicula (Si/No)? ").lower().strip()
        
        if opc == "si":
            del pelis[peli]
            print(f"\n\t... ¡La película '{peli}' ha sido eliminada con éxito! ...")
            funciones.accionExitosa()
        else:
            print("\n\t... Operación cancelada. La película no fue borrada. ...")
            funciones.accionExitosa()
            
    else:
        input("\n\t... ¡No existe la pelicula a borrar, verifique! ...")

def modificarPeliculas(pelis, campos_obligatorios):

    print("\n\t\t\t...::: MODIFICAR PELÍCULA :::... \n")
    
    if not pelis:
        print("\t\tNo hay películas registradas en el catálogo.")
        funciones.accionExitosa()
        return

    print("\t\t--- Películas disponibles para modificar ---")
    nombres_peliculas = list(pelis.keys())
    for i in range(0, len(nombres_peliculas)):
        print(f"\t\t[{i+1}] {nombres_peliculas[i]}")
    print("\t\t---------------------------------------------\n")

    peli_modificar = input("Escribe el nombre de la película que deseas modificar: ").upper().strip()
    
    if peli_modificar in pelis:
        print(f"\n\tModificando los datos de: {peli_modificar}")
        print("\t(Introduce los nuevos valores para cada campo)\n")
        
        nuevos_datos = {}
        
        for campo in campos_obligatorios:
            nuevo_valor = input(f"Introduce el nuevo/a {campo}: ").upper().strip()
            nuevos_datos[campo] = nuevo_valor
            
        pelis[peli_modificar] = nuevos_datos
        
        print(f"\n\t... ¡La película '{peli_modificar}' ha sido modificada con éxito! ...")
        funciones.accionExitosa()
        
    else:
        input("\n\t... ¡No existe la película a modificar, verifique! ...")

def buscarpelicas2(pelis):
    print("\n\t\t\t...::: BUSCAR PELÍCULA :::... \n")

    peli = input("Introduce el nombre de la película que deseas buscar: ").upper().strip()
    noencontre=True
    for i in pelis:
        if i == peli:
            print("La caracteristica es: ", peli, " y su valor es: ", pelis[peli])
            funciones.esperarTecla()
            noencontre = False
        if noencontre:
            input("No existe")

def borrarpelicula2(pelis):
    print("\n\t\t\t...::: BORRAR PELÍCULA :::... \n")

    peli = input("Introduce el nombre de la película que deseas borrar: ").upper().strip()
    noencontre=True
    for i in pelis:
        if i == peli:
            noencontre = False
            opc=""
            while opc != "si" and opc != "no":
                opc = input("Etas seguro de eliminar si/no").lower().strip()
            if opc == "si":
                caracteristica = peli
    if noencontre:
        print("No existe")
    else:
        pelis.pop(caracteristica)
        funciones.accionExitosa()

def modificarpelicula2(pelis):
    print("\n\t\t\t...::: MODIFICAR PELÍCULA :::... \n")

    peli = input("Introduce el nombre de la película que deseas modificar: ").upper().strip()
    noencontre=True
    for i in pelis:
        if i == peli:
            noencontre = False
            print("la caracteristica a buscar es: ", peli," y su valor actual es: ", pelis[peli])
            opc=""
            while opc != "si" and opc != "no":
                opc = input("Etas seguro de modificar si/no").lower().strip()
            if opc == "si":
                pelis[peli] =  input("Escribe el nuevo valor de esta caracterista: ").lower().strip()
                funciones.accionExitosa()
    if noencontre:
        print("No existe")
            