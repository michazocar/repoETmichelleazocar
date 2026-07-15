dicclibros()
diccprestamos()
 
def validartitulo(nombretitulo):
    nombre_titulo=nombre.strip()
    if len (nombre_titulo)>0 and all (x.ishalpha()or x.isspace()for x in nombre_titulo):
        return True
    return False

def validarautor(nombreautor):
    nombre_autor=nombre.strip()
    if len (nombre_autor)>0 and all (x.ishalpha()or x.isspace()for x in nombre_autor):
        return True
    return False

def validarcodigo(codigo):
    codigo=codigo.strip()
    if len (codigo)>0:



def mostrarmenu(dicclibros,diccprestamos):

    print("\n" + "=" *40)
    print("=====libreria=======")
    print("1.copias por genero")
    print("2. busqueda de libros por rango de multas")
    print("3. actualizar multa de libro")
    print("4. agregar libro")
    print("5. eliminar libro")
    print("6. salir")
    print("\n" + "=" *40)

def elegiropcion(dicclibros):
    opcion=input("seleccione una opcion (1-6):").strip()
    if opcion in ["1", "2", "3", "4", "5", "6"]:
        return opcion

    else:
        print("opcion invalida, intente del 1 al 6")
        return none

def copiasporgenero(dicclibros):
    genero=input("ingrese el genero a consultar")
    
    
def busquedasdelibrosporrangodemulta(diccprestamos):
    codigo=input("ingrese el codigo del libro que desea buscar")
    if not validartitulo(titulo):
        print("codigo invalido")
        return
    multa=input("ingrese una nueva multa")
    if not validartitulo(titulo):
        print("la multa no existe")
    multa=input("desea ingresar otra multa s/n")
    multa=input("ingrese una nueva multa")    
    dicclibros[titulo]={
        ´Loo1´: [´sombras del sur´, ´a.rojas´,´novela´, 2019,´adespress´, false],
        ´Loo2´: [´python en ruta´, ´m.diaz´, ´tecnologia´, 2023, çodebooks´, true],
        ´Loo3´: [´mar y viento´, ´c.silva´, ´poesia´, 2017, ´litoral´, false]
        ´L004´: [´historia breve´, ´j. perez´, ´historia´, 2015, ´cronos´, false]
        ´L005´: [´mundos lejanos, ´l. torres´, çiencia ficcion´, 2021, ´orion´,true]
        ´L006´: [´cocina simple´,´r. soto´,´cocina´, 2018, ´sabores´,false]
        }

    diccprestamos[titulos]={
        ´L001´:[500,4],
        ´L002´:[700,0],
        ´L003´:[300,10],
        ´L004´:[400, 2],
        ´L005´:[600, 1],
        ´L006´:[350, 6]
        }

        
def actualizarmultadelibros(diccprestamos):
    codigo=("ingrese el codigo del libro")

def agregarlibro(dicclibros):
    print("ingreso de libro")
    libro= input ("ingrese el codigo del libro")
    titulo= input("ingrese el titulo del libro")
    autor= input("ingrese el autor del libro")
    genero=input("ingrese el genero del libro")

    

def eliminarlibro(dicclibros,diccprestamos):
    print("eliminar registro")
    nombretitulo= input("ingrese el titulo del libro que desea eliminar")

    if titulo in dicclibros and titulo in diccprestamos:
        nombre_l=dicclibros[titulo] ["nombre"]
    nombre_d=diccprestamos[titulo] ["nombre"]
    del dicclibros[titulo]
    del diccprestamos[titulo]
    print(F"se elimino con exito el registro del {nombre_l} y del {nombre_d}")
    print("\n" *55)
    
while True:
    mostraropcion
    opcion=elegiropcion()

    if opcion =="1":
        copiasporgenero()
    elif opc =="2":
        busquedadelibrosporrangodemulta
    elif opc =="3":
        actualizarmultadelibro
    elif opc =="4":
        agregarlibro
    elif opc =="5":
        eliminarlibro
    elif opc =="6":   
        print("programa finalizado")
        break




     
