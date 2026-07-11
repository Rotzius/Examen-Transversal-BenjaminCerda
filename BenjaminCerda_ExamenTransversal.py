productos = {}
stock = {}

def leer_opcion():
    while True:
        try:
            opcion = int(input('Ingrese una opción (1-6): '))
            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print('Debe seleccionar una opción válida')
        except ValueError:
            print('Debe seleccionar una opción válida')

def buscar_codigo(codigo, stock_dict):

    codigo_mayuscula = codigo.upper()
    if codigo_mayuscula in stock_dict:
        return True
    else:
        return False

def validar_codigo(codigo, productos_dict):
    if codigo == "" or codigo.isspace():
        return False

    if codigo.upper() in productos_dict:
        return False
    return True

def validar_nombre(nombre):
    if nombre == "" or nombre.isspace():
        return False
    return True

def validar_categoria(categoria):
    if categoria == "" or categoria.isspace():
        return False
    return True

def validar_marca(marca):
    if marca == "" or marca.isspace():
        return False
    return True

def validar_peso_kg(peso_kg):
    if peso_kg <= 0:
        return False
    return True

def validar_es_importado(es_importado):
    if es_importado == 's' or es_importado == 'n':
        return True
    return False   

def validar_es_para_cachorro(es_para_cachorro):
    if es_para_cachorro == 's' or es_para_cachorro == 'n':
        return True
    return False  

def validar_precio(precio):
    if precio <= 0:
        return False
    return True

def validar_unidades(unidades):
    if unidades >= 0:
        return True
    return False

def unidades_categoria(categoria, productos_dict, stock_dict):
    unidades_totales = 0
    categoria_buscar = categoria.lower()

    for codigo in productos_dict:
        datos_producto = productos_dict[codigo]
        categoria_producto = datos_producto[1].lower() 
        
        if categoria_producto == categoria_buscar:

            datos_stock = stock_dict[codigo]
            unidades_totales = unidades_totales + datos_stock[1]
            
    print(f'El total de unidades disponibles es: {unidades_totales}')

def busqueda_precio(p_min, p_max, productos_dict, stock_dict):
    lista_resultados = []
    
    for codigo in stock_dict:
        datos_stock = stock_dict[codigo]
        precio = datos_stock[0] 
        unidades = datos_stock[1] 
        
        if precio >= p_min and precio <= p_max and unidades > 0:
            datos_producto = productos_dict[codigo]
            nombre_producto = datos_producto[0] 
            
            formato = f"{nombre_producto}--{codigo}"
            lista_resultados.append(formato)
            
    if len(lista_resultados) > 0:
        lista_resultados.sort() 
        print(f"Los productos encontrados son: {lista_resultados}")
    else:
        print("No hay productos en ese rango de precios.")

def actualizar_precio(codigo, nuevo_precio, stock_dict):
    codigo_mayuscula = codigo.upper()

    if buscar_codigo(codigo_mayuscula, stock_dict) == True:
        stock_dict[codigo_mayuscula][0] = nuevo_precio
        return True
    else:
        return False

def agregar_producto(productos_dict, stock_dict, codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades):
    codigo_mayuscula = codigo.upper()
    

    if es_importado == 's':
        importado_bool = True
    else:
        importado_bool = False
        
    if es_para_cachorro == 's':
        cachorro_bool = True
    else:
        cachorro_bool = False
        

    productos_dict[codigo_mayuscula] = [nombre, categoria, marca, peso_kg, importado_bool, cachorro_bool]
    stock_dict[codigo_mayuscula] = [precio, unidades]
    return True

def eliminar_producto(codigo, productos_dict, stock_dict):
    codigo_mayuscula = codigo.upper()
    if buscar_codigo(codigo_mayuscula, stock_dict) == True:

        del productos_dict[codigo_mayuscula]
        del stock_dict[codigo_mayuscula]
        return True
    else:
        return False

def mostrar_menu():
    while True:
        print('''\n========== MENÚ PRINCIPAL ==========
1. Unidades por categoría
2. Búsqueda de productos por rango de precio
3. Actualizar precio de producto
4. Agregar producto
5. Eliminar producto
6. Salir
=====================================
''')
        
        opcion_ingresada = leer_opcion()

        # -- Unidades por categoría --
        if opcion_ingresada == 1:
            categoria = input('Ingrese categoría a consultar: ').strip()
            unidades_categoria(categoria, productos, stock)

        # -- Búsqueda de productos por rango de precio --
        elif opcion_ingresada == 2:
            try:
                p_min = int(input('Ingrese precio mínimo: '))
                p_max = int(input('Ingrese precio máximo: '))

                busqueda_precio(p_min, p_max, productos, stock)
            except ValueError:
                print('Debe ingresar valores enteros')

        # -- Actualizar precio de producto --
        elif opcion_ingresada == 3:
            while True:
                codigo = input('Ingrese código del producto: ').strip()
                try:
                    nuevo_precio = int(input('Ingrese nuevo precio: '))
                    if validar_precio(nuevo_precio) == True:
                        if actualizar_precio(codigo, nuevo_precio, stock) == True:
                            print('Precio actualizado')
                        else:
                            print('El código no existe')
                    else:
                        print('Error de Validación! El precio debe ser mayor a cero.')
                except ValueError:
                    print('Debe ingresar valores enteros')
                
                respuesta = input('¿Desea actualizar otro precio (s/n)?: ').strip().lower()
                if respuesta == 'n':
                    break 

        # -- Agregar producto -- 
        elif opcion_ingresada == 4:
            codigo = input('Ingrese el código del producto (sin espacios): ').strip()
            if validar_codigo(codigo, productos) == True:

                nombre = input('Ingrese el nombre del producto: ').strip()
                if validar_nombre(nombre) == True:

                    categoria = input('Ingrese la categoria del producto: ').strip()
                    if validar_categoria(categoria) == True:

                        marca = input('Ingrese la marca del producto: ')
                        if validar_marca(marca) == True:

                            try:
                                peso_kg = float(input('Ingrese el peso en KG del producto: '))
                                if validar_peso_kg(peso_kg) == True:

                                    es_importado = input('¿Es importado? (s/n): ').strip().lower()
                                    if validar_es_importado(es_importado) == True:
                                        
                                        es_para_cachorro = input('¿Es para cachorro? (s/n): ').strip().lower()
                                        if validar_es_para_cachorro(es_para_cachorro) == True:
                                        
                                            try:
                                                precio = int(input('Ingrese el precio del producto: '))
                                                if validar_precio(precio) == True:

                                                    try:
                                                        unidades = int(input('Ingrese las unidades del producto: '))
                                                        if validar_unidades(unidades) == True:

                                                            if agregar_producto(productos, stock, codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades) == True:
                                                                print('Producto agregado')
                                                            else:
                                                                print('El código ya existe.')
                                                        else:
                                                            print('Error de Validación! Las unidades no deben ser menores a cero.')
                                                    except ValueError:
                                                        print('Error de Validación! Debe ingresar valores enteros.')
                                                else:
                                                    print('Error de Validación! El precio debe ser mayor a cero.')
                                            except ValueError:
                                                print('Error de Validación! Debe ingresar valores enteros.')
                                        else:
                                            print('Error de Validación! No se escribió "s" o "n".')
                                    else:
                                        print('Error de Validación! No se escribió "s" o "n".')
                                else:
                                    print('Error de Validación! El número decimal debe ser mayor a 0.')
                            except ValueError:
                                print('Error de Validación! Solo se permiten ingresar números.')
                        else:
                            print('Error de validación! La marca está vacía o contiene solo espacios.')
                    else:
                        print('Error de validación! La categoría está vacía o contiene solo espacios.')
                else:
                    print('Error de validación! El nombre está vacío o contiene solo espacios.')
            else:
                print('Error de validación! El código ya existe, está vacío o contiene solo espacios.')


        elif opcion_ingresada == 5:
            codigo = input('Ingrese código del producto: ').strip()
            if eliminar_producto(codigo, productos, stock) == True:
                print('Producto eliminado')
            else:
                print('El código no existe')

        elif opcion_ingresada == 6:
            print('Programa finalizado.')
            break


mostrar_menu()