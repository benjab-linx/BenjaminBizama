juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate']
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2]
}


def validar_no_vacio(texto):
    return len(texto.strip()) > 0

def validar_clasificacion(clasif):
    return clasif.upper() in ['E', 'T', 'M']

def validar_multiplayer(resp):
    return resp.lower() in ['s', 'n']

def validar_precio(precio_str):
    try:
        valor = int(precio_str)
        return valor > 0
    except ValueError:
        return False

def validar_stock(stock_str):
    try:
        valor = int(stock_str)
        return valor >= 0
    except ValueError:
        return False


def leer_opcion():
    try:
        opc = int(input("Ingrese opción: "))
        if 1 <= opc <= 6:
            return opc
        else:
            print("Debe seleccionar una opción válida")
            return None
    except ValueError:
        print("Debe seleccionar una opción válida")
        return None

def stock_plataforma(plataforma, dic_juegos, dic_inventario):
    total_stock = 0
    for cod, datos in dic_juegos.items():
        if datos[1].lower() == plataforma.lower():
            if cod in dic_inventario:
                total_stock += dic_inventario[cod][1]
    print(f"El total de stock disponibles es: {total_stock}")

def busqueda_precio(p_min, p_max, dic_juegos, dic_inventario):
    resultados = []
    for cod, datos in dic_inventario.items():
        precio = datos[0]
        stock = datos[1]
        if p_min <= precio <= p_max and stock > 0:
            if cod in dic_juegos:
                titulo = dic_juegos[cod][0]
                resultados.append(f"{titulo}--{cod}")
    
    if resultados:
        resultados.sort()
        print(f"Los juegos encontrados son: {resultados}")
    else:
        print("No hay juegos en ese rango de precios.")

def buscar_codigo(codigo, diccionario):
    for cod in diccionario.keys():
        if cod.upper() == codigo.upper():
            return True
    return False

def obtener_codigo_real(codigo, diccionario):
    for cod in diccionario.keys():
        if cod.upper() == codigo.upper():
            return cod
    return codigo.upper()

def actualizar_precio(codigo, nuevo_precio, dic_inventario):
    if buscar_codigo(codigo, dic_inventario):
        cod_real = obtener_codigo_real(codigo, dic_inventario)
        dic_inventario[cod_real][0] = nuevo_precio
        return True
    return False

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock, dic_juegos, dic_inventario):
    if buscar_codigo(codigo, dic_juegos):
        return False
    
    cod_upper = codigo.upper()
    mp_bool = True if multiplayer.lower() == 's' else False
    
    dic_juegos[cod_upper] = [
        titulo.strip(), 
        plataforma.strip(), 
        genero.strip(), 
        clasificacion.upper(), 
        mp_bool, 
        editor.strip()
    ]
    dic_inventario[cod_upper] = [int(precio), int(stock)]
    return True

def eliminar_juego(codigo, dic_juegos, dic_inventario):
    if buscar_codigo(codigo, dic_juegos):
        cod_real = obtener_codigo_real(codigo, dic_juegos)
        dic_juegos.pop(cod_real, None)
        dic_inventario.pop(cod_real, None)
        return True
    return False



programa_activo = True

while programa_activo:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")
    
    opcion = leer_opcion()
    
    
    if opcion is not None:
        
        if opcion == 1:
            plat = input("Ingrese plataforma a consultar: ")
            stock_plataforma(plat, juegos, inventario)
            
        elif opcion == 2:
            rango_valido = False
            while not rango_valido:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        rango_valido = True  # Reemplaza al 'break'
                    else:
                        print("Valores incoherentes (mínimo debe ser menor o igual al máximo y mayores a cero).")
                except ValueError:
                    print("Debe ingresar valores enteros")
            
            busqueda_precio(p_min, p_max, juegos, inventario)
            
        elif opcion == 3:
            bucle_actualizar = True
            while bucle_actualizar:
                cod = input("Ingrese código del juego: ")
                precio_in = input("Ingrese nuevo precio: ")
                
                if validar_precio(precio_in):
                    precio_int = int(precio_in)
                    if actualizar_precio(cod, precio_int, inventario):
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                else:
                    print("Precio inválido. Debe ser un entero mayor a cero.")
                
                resp = input("¿Desea actualizar otro precio (s/n)?: ").lower()
                if resp != 's':
                    bucle_actualizar = False  # Reemplaza al 'break'
                    
        elif opcion == 4:
           
            datos_correctos = True
            
            cod = input("Ingrese código del juego: ")
            if not validar_no_vacio(cod):
                print("Error: Código no puede estar vacío.")
                datos_correctos = False
            elif buscar_codigo(cod, juegos):
                print("El código ya existe")
                datos_correctos = False
                
            if datos_correctos:
                tit = input("Ingrese título: ")
                if not validar_no_vacio(tit):
                    print("Error: Título inválido.")
                    datos_correctos = False
                    
            if datos_correctos:
                plat = input("Ingrese plataforma: ")
                if not validar_no_vacio(plat):
                    print("Error: Plataforma inválida.")
                    datos_correctos = False
                    
            if datos_correctos:
                gen = input("Ingrese género: ")
                if not validar_no_vacio(gen):
                    print("Error: Género inválido.")
                    datos_correctos = False
                    
            if datos_correctos:
                clas = input("Ingrese clasificación (E, T, M): ")
                if not validar_clasificacion(clas):
                    print("Error: Clasificación inválida.")
                    datos_correctos = False
                    
            if datos_correctos:
                mult = input("¿Es multiplayer? (s/n): ")
                if not validar_multiplayer(mult):
                    print("Error: Respuesta de multiplayer inválida.")
                    datos_correctos = False
                    
            if datos_correctos:
                edit = input("Ingrese editor: ")
                if not validar_no_vacio(edit):
                    print("Error: Editor inválido.")
                    datos_correctos = False
                    
            if datos_correctos:
                prec = input("Ingrese precio: ")
                if not validar_precio(prec):
                    print("Error: Precio debe ser entero mayor a cero.")
                    datos_correctos = False
                    
            if datos_correctos:
                stk = input("Ingrese stock: ")
                if not validar_stock(stk):
                    print("Error: Stock debe ser entero mayor o igual a cero.")
                    datos_correctos = False
            
            if datos_correctos:
                if agregar_juego(cod, tit, plat, gen, clas, mult, edit, prec, stk, juegos, inventario):
                    print("Juego agregado")
                else:
                    print("El código ya existe")
                
        elif opcion == 5:
            cod = input("Ingrese el código del juego a eliminar: ")
            if eliminar_juego(cod, juegos, inventario):
                print("Juego eliminado")
            else:
                print("El código no existe")
                
        elif opcion == 6:
            print("Programa finalizado.")
            programa_activo = False  