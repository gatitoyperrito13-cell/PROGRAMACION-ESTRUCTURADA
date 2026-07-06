'''
Crear un proyecto que permita gestionar (administrar) peliculas. Colocar un menu de opciones: Agregar, Borrar, Modificar, Mostrar, Buscar, Limpiar una lista de peliculas.

Notas: 
1.- Utilizar funciones y mandar llamar desde otro archivo (modulo)
2.- Utilizar dict para almacenar los atributos (nombre,categoria,clasificacion,genero,idioma) de peliculas
3.- Utilizar o implementar BD relacional con MySQL para guardar la información

'''
import funciones
from peliculas import peliculas

pelis={}
campos_obli = []
opc="1"
if len(pelis) == 0:
        funciones.borrarPantalla()
        print("La tabla está vacía. Vamos a configurarla.")
        entrada = input("Introduce las características separadas por comas: ").upper().strip()
        campos_obli = [campo.strip() for campo in entrada.split(",")]
        print(f"Configuración guardada. Campos a registrar: {campos_obli}\n")
        funciones.esperarTecla()
        print("La tabla tiene datos.")
        funciones.borrarPantalla()
        opc=peliculas.menuPrincipal()
        match opc:
                case "1":
                        funciones.borrarPantalla()
                        peliculas.agregarPeliculas(pelis, campos_obli)
                case "2":
                        funciones.borrarPantalla()
                        peliculas.borrarPeliculas(pelis)
                case "3":
                        funciones.borrarPantalla()
                        peliculas.modificarPeliculas(pelis, campos_obli)
                case "4":
                        funciones.borrarPantalla()
                        peliculas.mostrarPeliculas(pelis, campos_obli)
                case "5":
                        funciones.borrarPantalla()
                        peliculas.buscarPeliculas(pelis, campos_obli)
                case "6":
                        funciones.borrarPantalla()
                        peliculas.limpiarPeliculas(pelis)
                case "7":
                        funciones.borrarPantalla()
                        funciones.terminar()
                case _:
                        funciones.opcionInvalida()

        while opc!="7":

                        print("La tabla tiene datos.")
                        funciones.borrarPantalla()
                        opc=peliculas.menuPrincipal()
                        match opc:
                                case "1":
                                        funciones.borrarPantalla()
                                        peliculas.agregarPeliculas(pelis,campos_obli)
                                case "2":
                                        funciones.borrarPantalla()
                                        peliculas.borrarPeliculas(pelis)
                                case "3":
                                        funciones.borrarPantalla()
                                        peliculas.modificarPeliculas(pelis, campos_obli)
                                case "4":
                                        funciones.borrarPantalla()
                                        peliculas.mostrarPeliculas(pelis, campos_obli)
                                case "5":
                                        funciones.borrarPantalla()
                                        peliculas.buscarPeliculas(pelis, campos_obli)
                                case "6":
                                        funciones.borrarPantalla()
                                        peliculas.limpiarPeliculas(pelis)
                                case "7":
                                        funciones.borrarPantalla()
                                        funciones.terminar()
                                case _:
                                        funciones.opcionInvalida()

