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
opc="1"
while opc!="7":
    funciones.borrarPantalla()
    opc=peliculas.menuPrincipal() 
    match opc:
        case "1":
                funciones.borrarPantalla()
                peliculas.agregarCaracteristicasPeliculas(pelis)
        case "2":
                funciones.borrarPantalla()
                peliculas.borrarCaracteristicasPeliculas(pelis)
        case "3":
                funciones.borrarPantalla()
                peliculas.modificarCaracteristicasPeliculas(pelis)
        case "4":
                funciones.borrarPantalla()
                peliculas.mostrarCaracteristicasPeliculas(pelis)
        case "5":
                funciones.borrarPantalla()
                peliculas.buscarCaracteristicasPeliculas(pelis)
        case "6":
                funciones.borrarPantalla()
                peliculas.limpiarCaracteristicasPeliculas(pelis)
        case "7":
                funciones.borrarPantalla()
                funciones.terminar()
        case _:
                funciones.opcionInvalida()