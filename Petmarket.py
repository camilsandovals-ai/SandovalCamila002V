def validar_entero_positivo(valor):
    try:
        valor_entero = int(valor)
        return valor_entero > 0
    except ValueError:
        return False

def validar_texto(texto):
    return texto.strip() != ""

def validar_si_no(valor):
    valor = valor.strip().lower()
    return valor == "s" or valor == "n"

def convertir_s_n(valor):
    if valor == "s":
        return True
    elif valor == "n":
        return False

def leer_opcion(mensaje):
    while True:
        try:
            opcion = int (input (mensaje))
            if (opcion < 1) or (opcion > 6):
                print ("¡Error! La opción debe estar entre 1 y 6")
                continue
            return opcion
        except ValueError:
            print ("¡Error! La opción ingresada debe ser un número entero")

def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print ("=====================================")

def unidades_categoria(productos, stock, categoria):
    suma_unidades = 0
    for llave in productos:
        if categoria == productos[llave][1]:
            suma_unidades = suma_unidades + stock[llave][1]
    print (f"La cantidad de unidades de la categoría {categoria} disponibles en total es: {suma_unidades}")

def busqueda_precio(productos, stock, p_min, p_max):
    while True:
        try:
            p_min = int(input("Ingrese el precio mínimo: "))
            p_max = int(input("Ingrese el precio máximo: "))
            if p_min < 0 or p_max < 0:
                print("Los precios deben ser positivos.")
            elif p_min > p_max:
                print("El precio mínimo no puede ser mayor que el precio máximo.")
            else:
                encontrados = []
                for llave in stock:
                    precio = stock[llave][0]
                    unidades = stock[llave][1]
                    if ((precio >= p_min)) and (precio <= p_max) and (unidades != 0):
                        nombre = productos[llave][0]
                        encontrados.append(f"Código: {llave}, Nombre: {nombre}, Precio: {precio}, Unidades: {unidades}")
                    encontrados.sort()
                if len(encontrados) == 0:
                    print("No se encontraron productos en el rango de precio especificado.")
                else:
                    print("Productos encontrados:")
                    for productos in encontrados:
                        print(productos)
        except ValueError:
            print("Debe ingresar valores enteros.")

def buscar_codigo(productos, codigo):
    codigo = codigo.strip().upper()
    for codigo in productos:
        if codigo.upper() == codigo:
            return True
    return False

def validar_codigo_nuevo(productos, codigo):
    codigo = codigo.strip().upper()
    if buscar_codigo(productos, codigo):
        return False
    return True

def actualizar_precio(productos, stock, nuevo_precio, codigo):
    while True:
        if buscar_codigo(productos, codigo) == True:
            precio = int(nuevo_precio)
            if nuevo_precio < 0:
                print ("El precio debe ser un número entero mayor a cero: ")
                continue
            stock[codigo][0] = precio
            print(f"Precio del producto con código {codigo} actualizado a {precio}.")
            repetir = str ("¿Desea actualizar otro precio? (s/n)")
            repetir = repetir.strip().lower()
            if repetir == "s":
                return
            else: 
                break

def validar_codigo(productos, codigo):
    while validar_codigo_nuevo(productos, codigo):
        print("El código ya existe. Ingrese un código único.")
        codigo = input("Ingrese el código del producto: ").strip().upper()
        return False
    return True

def validar_nombre():
    nombre = input("Ingrese el nombre del producto: ").strip()
    while not validar_texto(nombre):
        print("El nombre no puede estar vacío.")
        nombre = input("Ingrese el nombre del producto: ").strip()
        return False
    return True

def validar_categoria():
    categoria = input("Ingrese la categoría del producto: ").strip()
    while not validar_texto(categoria):
        print("La categoría no puede estar vacía.")
        categoria = input("Ingrese la categoría del producto: ").strip()
        return False
    return True

def validar_marca():
    marca = input("Ingrese la marca del producto: ").strip()
    while not validar_texto(marca):
        print("La marca no puede estar vacía.")
        marca = input("Ingrese la marca del producto: ").strip()
        return False
    return True

def validar_peso_kg():
    peso_kg = float(input("Ingrese el peso del producto: "))
    while not validar_entero_positivo(peso_kg):
        print("El precio debe ser un número positivo.")
        peso_kg= input("Ingrese el peso del producto: ").strip()
        return False
    return True

def validar_es_importado():
    es_importado = input("¿El producto es importado? (s/n): ").strip()
    while not validar_si_no(es_importado):
        print("El campo no puede estar vacío")
        es_importado = input("¿El producto es importado? (s/n): ").strip()
        return False
    return True

def validar_es_para_cachorro():
    es_para_cachorro = input("¿El producto es para cachorro? (s/n): ").strip().lower()
    while not validar_si_no(es_para_cachorro):
        print("Por favor, ingrese 's' o 'n' para indicar si el producto es para cachorro.")
        es_para_cachorro = input("Por favor, ingrese 's' o 'n' para indicar si el producto es para cachorro.").strip().lower()
        return False
    return True

def validar_unidades():
    unidades_input = input("Ingrese la cantidad de unidades en stock: ").strip()
    while not validar_entero_positivo(unidades_input):
        print("La cantidad de unidades debe ser un número entero positivo.")
        unidades_input = input("Ingrese la cantidad de unidades en stock: ").strip()
        return False
    return True

def validar_precio():
    precio_input = input("Ingrese el precio del producto: ").strip()
    while not validar_entero_positivo(precio_input):
        print("El precio debe ser un número entero positivo.")
        precio_input = input("Ingrese el precio del producto: ").strip()
        return False
    return True

def agregar_producto(productos, stock, codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades):
        es_para_cachorro = convertir_s_n(es_para_cachorro)
        productos[codigo] = [nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro]
        stock[codigo] = [precio, unidades]
        return True

def eliminar_producto(productos, stock, codigo):
        if buscar_codigo == True:
            del productos[codigo]
            del stock[codigo]
            print(f"Producto con código {codigo} eliminado exitosamente.")
            return True
        else:
            return False
        
def main():
    productos = {
        'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
        'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
        'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
        'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
        'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
        'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False],
    }
    stock = {
        'M001': [32990, 12],
        'M002': [9990, 0],
        'M003': [5490, 25],
        'M004': [7990, 5],
        'M005': [11990, 7],
        'M006': [24990, 3],
    }
    while True:
        mostrar_menu()
        opcion = leer_opcion("Ingrese la opción del menú: ")
        match opcion:
            case 1: 
                categoria = str(input("Ingrese la categoría a buscar: ")).lower().strip()
                unidades_categoria(productos, stock, categoria)
            case 2:
                p_min = 0
                p_max = 0
                nombre = ""
                busqueda_precio(productos, stock, p_min, p_max)
            case 3:
                codigo = str(input("Ingrese el código del producto a actualizar: ")).upper().strip()
                if buscar_codigo(productos, codigo) == True:
                    nuevo_precio = int (input ("Ingrese el nuevo precio del producto: "))
                    if actualizar_precio(productos, stock, nuevo_precio, codigo) == True:
                        print ("Precio actualizado")
                    print ("Codigo no encontrado")
            case 4:
                codigo = input("Ingrese el código del producto: ").strip().upper()
                codigo = validar_codigo(productos, codigo)
                nombre = validar_nombre()
                categoria = validar_categoria()
                marca = validar_marca ()
                peso_kg = validar_peso_kg()
                es_importado = validar_es_importado()
                es_para_cachorro = validar_es_para_cachorro()
                unidades = validar_unidades()
                precio = validar_precio()
                if ((codigo == True) and (nombre == True) and (categoria == True) and (marca == True) and (peso_kg == True) and (es_importado == True) and (es_para_cachorro == True) and (unidades == True) and (precio == True)):
                    if agregar_producto(productos, stock, codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades):
                        print ("Producto agregado")
                    else:
                        print ("El código ya existe")
            case 5:
                codigo = str(input("Ingrese el código del producto a eliminar: ")).upper().strip()
                buscar_codigo(productos, codigo)
                if not eliminar_producto(productos, stock, codigo):
                    print ("Producto eliminado")
                else: 
                    print ("El código no existe")
            case 6:
                print ("Programa finalizado.")
                break

main()                   