
def validarCodigo(codigo):
    return codigo.strip()!= ""

def validarTitulo(titulo):
    return titulo.strip()!= ""

def validarAutor(autor):
    return autor.strip()!= ""

def validarGenero(genero):
    return genero.strip()!= ""

def validarAnio(anio):
    return anio > 0

def validarEditorial(editorial):
    return editorial.strip()!= ""

def validarNovedad(novedad):
    return novedad.strip()!= ""

def validarCopias(copias):
    return copias >=0

def validarMulta(multa):
    return multa > 0

def contadorLibros(prestamos, ):
    cont=0
    for codigo in prestamos:
        if(prestamos[codigo][0] == buscar_codigo):
            cont=cont+1
    return cont

def buscarGenero(libros, generoBuscar):
    for genero in libros:
        if(libros[genero][3])==generoBuscar:
            return genero
    return -1

def copias_genero(libros, generoBuscar):
    print("\nCopias por Genero")

    generoBuscar=input("Ingrese el genero a consultar: ").upper

    pos=buscarGenero(libros, generoBuscar)

    if(pos!=-1):
        print(f"Total de copias disponibles es: {contadorLibros}")

def busqueda_multa(multa_min, multa_max):
    print()

def actualizarMulta(prestamos):

    print("\nActualizar Multa")

def agregarLibro(libros):


    print("\nAgregar Libro")

    while True:
        codigo=input("Ingrese el codigo del libro: ")
        if validarCodigo(codigo):
            break
        print("**No puede estar en blanco**")

    while True:
        titulo=input("Ingrese el titulo del libro: ")
        if validarTitulo(titulo):
            break
        print("**No puede estar en blanco**")

    while True:
        autor=input("Ingrese el autor del libro: ")
        if validarAutor(autor):
            break
        print("**No puede estar en blanco**")

    while True:
        genero=input("Ingrese el genero del libro: ")
        if validarGenero(genero):
            break
        print("**No puede estar en blanco**")

    while True:
        anio=int(input("Ingrese el año del libro: "))
        if validarAnio(anio):
            break
        print("**Debe ser mayor a cero")

    while True:
        editorial=input("Ingrese la editorial del libro: ")
        if validarEditorial(editorial):
            break
        print("**No puede estar en blanco**")


        while True:
            novedad=input("Es novedad (s/n): ")
            if validarNovedad(novedad):
                break
        print("**No puede estar en blanco**")
    while True:
        multa=int(input("Ingrese la multa del libro: "))
        if validarMulta(multa):
            break
        print("**Debe ser mayor a cero**")

    while True:
        copias=input("Ingrese copias disponibles: ")
        if validarCopias(copias):
            break
        print("**Debe ser mayor o igual a cero")

    diclibros={'codigo': codigo,
               'titulo': titulo,
               'autor': autor,
               'genero': genero,
               'anio': anio,
               'editorial': editorial,
               'novedad': novedad,
               'multa': multa,
               'copias': copias}

    diclibros.append(libros)

def buscar_codigo(libros, codigo):

    for codigo in libros:
        if(libros[codigo][1]):
            return codigo
    return -1

def eliminar_libro(libros, prestamos):

    codigoBuscar=input("Ingrese el codigo del libro a eliminar: ")
    pos=buscar_codigo(libros, codigoBuscar)
    if(pos!=-1):
        del libros[pos]

        if pos in prestamos:
            del prestamos[pos]
        print("***Libro Eliminado***")

    else:
        print("*No se encontro el libro*")

def mostrarMenu():

    print("\nMENU PRINCIPAL")
    print("1.- Copias de genero\n2.- Busqueda de libros por rango de multa\n3.- Actualizar multa")
    print("4.- Agregar libro\n5.- Eliminar libro\n6.- Salir")

def leerOpcion():
    while True:
        try:
            op=int(input("Ingrese opcion (1-6): "))
            if(1<=op<=6):
                return op
        except ValueError:
            print("\n***Ingrese una opcion valida***")

def main():

    libros={'L001':['Sombras del Sur', 'A. Rojas', 'novela', 2019, 'AndesPress', False],
            'L002':['Python en Ruta','M. Diaz', 'tecnologia', 2023, 'CodeBooks', False],
            'L003':['Mar y Viento', 'C. Silva', 'poesia', 2017, 'Litoral', False],
            'L004':['Historia Breve', 'J. Perez', 'historia', 2015, 'Cronos', False],
            'L005':['Mundos lejanos', 'L. Torres', 'ciencia ficcion', 2021, 'Orion', True],
            'L006':['Cocina Simple', 'R. Soto', 'cocina', 2018, 'Sabores', False]}
    prestamos={'L001':[500, 4],
               'L002':[700, 0],
               'L003':[300, 10],
               'L004':[400, 2],
               'L005':[600, 1],
               'L006':[350, 6]}

    while True:

        mostrarMenu()
        op=leerOpcion()
    
        if(op==1):
            
            copias_genero(libros)

        elif(op==2):

            print("\nBusqueda de libos por multa")
            multaBuscar=int(input("Ingrese multa minima: "))

        elif(op==3):

            print("\nActualizar multa")
            
        elif(op==4):

            agregarLibro(libros)
            
        elif(op==5):

            print("\nEliminar libro")
            
        elif(op==6):
            
            print("\nPrograma Finalizado")
            break
            
if __name__=="__main__":
    main()