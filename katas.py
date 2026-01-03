from functools import reduce

# 1. Escribe una función que reciba una cadena de texto como parámetro y devuelva un diccionario con las frecuencias de cada letra en la cadena. Los espacios no deben ser considerados.
def frecuencia_letras(texto):
    frecuencias = {}
    for ch in texto:
        if ch != " ":
            frecuencias[ch] = frecuencias.get(ch, 0) + 1
    return frecuencias

# 2. Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map().
def doble_lista(nums):
    return list(map(lambda x: x * 2, nums))

# 3. Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.
def palabras_contiene(palabras, objetivo):
    resultado = []
    for p in palabras:
        if objetivo in p:
            resultado.append(p)
    return resultado

# 4. Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map().
def diferencia_listas(lista1, lista2):
    return list(map(lambda par: par[0] - par[1], zip(lista1, lista2)))

# 5. Escribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado (por defecto 5). La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual que nota_aprobado. Si es así, el estado será "aprobado"; de lo contrario, "suspenso". La función debe devolver una tupla que contenga la media y el estado.
def media_estado(notas, nota_aprobado=5):
    media = sum(notas) / len(notas)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return (media, estado)

# 6. Escribe una función que calcule el factorial de un número de manera recursiva.
def factorial(n):
    if n < 0:
        raise ValueError("No existe factorial de números negativos.")
    if n == 0  or n == 1:
        return 1
    return n * factorial(n - 1)

# 7. Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map().
def tuplas_strings(lista_tuplas):
    return list(map(str, lista_tuplas))

# 8. Escribe un programa que pida al usuario dos números e intente dividirlos. Si el usuario ingresa un valor no numérico o intenta dividir por cero, maneja esas excepciones de manera adecuada y muestra un mensaje indicando si la división fue exitosa o no.
def programa_division():
    try:
        a = float(input("Introduce el primer número: "))
        b = float(input("Introduce el segundo número: "))
        resultado = a / b
    except ValueError:
        print("División NO exitosa: debes introducir valores numéricos.")
    except ZeroDivisionError:
        print("División NO exitosa: no se puede dividir entre cero.")
    else:
        print("División exitosa. Resultado: ", resultado)

# 9. Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España. La lista de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]. Usa la función filter().
def filtrar_mascotas(mascotas):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    return list(filter(lambda m: m not in prohibidas, mascotas))

# 10. Escribe una función que reciba una lista de números y calcule su promedio. Si la lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente.
class ListaVaciaError(Exception):
    pass

def promedio_error(nums):
    if nums == []:
        raise ListaVaciaError("La lista está vacía, no se puede calcular el promedio.")
    return sum(nums) / len(nums)

# 11. Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un valor no numérico o un valor fuera del rango esperado (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.
def programa_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            raise ValueError("Edad fuera de rango.")
    except ValueError:
        print("Edad inválida. Debe ser un número entre 0 y 120.")
    else:
        print("Edad registrada correctamente: ", edad)

# 12. Genera una función que, al recibir una frase, devuelva una lista con la longitud de cada palabra. Usa la función map().
def longitudes_palabras(frase):
    palabras = frase.split()
    return list (map(lambda p: len(p), palabras))

# 13. Genera una función que, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no pueden estar repetidas. Usa la función map().
def mayusculas_minusculas(caracteres):
    unicas = set(caracteres)
    return list(map(lambda c: (c.upper(), c.lower()), unicas))

# 14. Crea una función que retorne las palabras de una lista que comiencen con una letra en específico. Usa la función filter().
def empiezan_con(palabras, letra):
    return list(filter(lambda p: p.startswith(letra), palabras))

# 15. Crea una función lambda que sume 3 a cada número de una lista dada.
sumar_3 = lambda lista: list(map(lambda x: x + 3, lista))

# 16. Escribe una función que tome una cadena de texto y un número entero n como parámetros y devuelva una lista de todas las palabras que sean más largas que n. Usa la función filter().
def palabra_mas_larga(texto, n):
    return list(filter(lambda p: len(p) > n, texto.split()))

# 17. Crea una función que tome una lista de dígitos y devuelva el número correspondiente. Por ejemplo, [5,7,2] corresponde al número 572. Usa la función reduce().
def digitos_numeros(digitos):
    return reduce(lambda acc, d: acc * 10 + d, digitos, 0)

# 18. Escribe un programa en Python que cree una lista de diccionarios con información de estudiantes (nombre, edad, calificación) y use filter para extraer a los estudiantes con una calificación mayor o igual a 90.
def estudiantes_top(estudiantes):
    return list(filter(lambda e: e["calificacion"] >= 90, estudiantes))

# 19. Crea una función lambda que filtre los números impares de una lista dada.
filtrar_impares = lambda lista: list(filter(lambda x: x % 2 != 0, lista))

# 20. Para una lista con elementos de tipo integer y string, obtén una nueva lista solo con los valores int. Usa la función filter().
def solo_ints(lista):
    return list(filter(lambda x: type(x) == int, lista))

# 21. Crea una función que calcule el cubo de un número dado mediante una función lambda.
cubo = lambda x: x ** 3

# 22. Dada una lista numérica, obtén el producto total de los valores. Usa la función reduce().
def producto_total(nums):
    return reduce(lambda acc, x: acc * x, nums, 1)

# 23. Concatena una lista de palabras. Usa la función reduce().
def concatenar_palabras(palabras):
    if palabras == []:
        return ""
    return reduce(lambda acc, p: acc + p, palabras)

# 24. Calcula la diferencia total en los valores de una lista. Usa la función reduce().
def diferencia_total(nums):
    if nums == []:
        return 0
    return reduce(lambda acc, x: acc - x, nums[1:], nums[0])

# 25. Crea una función que cuente el número de caracteres en una cadena de texto dada.
def contar_caracteres(texto):
    return len(texto)

# 26. Crea una función lambda que calcule el resto de la división entre dos números dados.
resto = lambda a, b: a % b

# 27. Crea una función que calcule el promedio de una lista de números.
def promedio(nums):
    if nums == []:
        raise ValueError("Lista vacía.")
    return sum(nums) / len(nums)

# 28. Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.
def primer_duplicado(lista):
    vistos = []
    for x in lista:
        if x in vistos:
            return x
        vistos.append(x)
    return None

# 29. Crea una función que convierta una variable en una cadena de texto y enmascare todos los caracteres con el carácter '#' excepto los últimos cuatro.
def enmascarar(valor):
    s = str(valor)
    if len(s) <= 4:
        return s
    return "#" * (len(s) - 4) + s[-4:]

# 30. Crea una función que determine si dos palabras son anagramas, es decir, si están formadas por las mismas letras pero en diferente orden.
def anagramas(p1, p2):
    a = "".join(p1.lower().split())
    b = "".join(p2.lower().split())
    return sorted(a) == sorted(b)
    
# 31. Crea una función que solicite al usuario ingresar una lista de nombres y luego un nombre para buscar en esa lista. Si el nombre está en la lista, imprime un mensaje indicando que fue encontrado; de lo contrario, lanza una excepción.
class NombreNoEncontradoError(Exception):
    pass

def buscar_nombre_lista():
    nombres = input("Introduce nombres separados por comas: ").split(",")
    nombres = [n.strip() for n in nombres if n.strip()]
    objetivo = input("Nombre a buscar: ").strip()

    if objetivo in nombres:
        print("Encontrado: ", objetivo)
    else:
        raise NombreNoEncontradoError("No se encontró el nombre en la lista.")

# 32. Crea una función que tome un nombre completo y una lista de empleados, busque el nombre en la lista y devuelva el puesto del empleado si se encuentra; de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí.
def puesto_empleado(nombre_completo, empleados):
    for emp in empleados:
        if emp["nombre"] == nombre_completo:
            return emp["puesto"]
    return "Esa persona no trabaja aquí."

# 33. Crea una función lambda que sume elementos correspondientes de dos listas dadas.
sumar_listas = lambda a, b: list(map(lambda par: par[0] + par[1], zip(a, b)))

# 34. Crea la clase Arbol
#     - Define un árbol genérico con un tronco y ramas como atributos.
#     - Métodos disponibles: crecer_tronco, nueva_rama, crecer_ramas, quitar_rama, info_arbol.
#     - Código a seguir:
#           - Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
#           - Implementar el método crecer_tronco para aumentar la longitud del tronco en una unidad.
#           - Implementar el método nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas.
#           - Implementar el método crecer_ramas para aumentar en una unidad la longitud de todas las ramas existentes.
#           - Implementar el método quitar_rama para eliminar una rama en una posición específica.
#           - Implementar el método info_arbol para devolver información sobre la longitud del tronco, el número de ramas y sus longitudes.
#               - Caso de uso:
#                   a. Crear un árbol.
#                   b. Hacer crecer el tronco una unidad.
#                   c. Añadir una nueva rama.
#                   d. Hacer crecer todas las ramas una unidad.
#                   e. Añadir dos nuevas ramas.
#                   f. Retirar la rama situada en la posición 2.
#                   g. Obtener información sobre el árbol.
class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        nuevas = []
        for r in self.ramas:
            nuevas.append(r + 1)
        self.ramas = nuevas

    def quitar_rama(self, posicion):
        if posicion < 1 or posicion > len(self.ramas):
            raise IndexError("Posición inválida.")
        self.ramas.pop(posicion - 1)

    def info_arbol(self):
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitud_ramas": self.ramas
        }
    
# 35. Crea la clase UsuarioBanco
# - Representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta corriente.
# - Métodos: retirar_dinero, transferir_dinero, agregar_dinero.
# - Código a seguir:
#       - Inicializar un usuario con nombre, saldo y un indicador (True o False) de cuenta corriente.
#       - Implementar retirar_dinero para sustraer dinero del saldo, lanzando un error si no es posible.
#       - Implementar transferir_dinero para transferir dinero desde otro usuario, lanzando un error en caso de fallo.
#       - Implementar agregar_dinero para aumentar el saldo del usuario.
#           - Caso de uso:
#               a. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo inicial de 50, ambos con cuenta corriente.
#               b. Agregar 20 unidades al saldo de Bob.
#               c. Transferir 80 unidades de Bob a Alicia.
#               d. Retirar 50 unidades del saldo de Alicia.
class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que 0.")
        if cantidad > self.saldo:
            raise ValueError("Saldo insuficiente.")
        self.saldo -= cantidad

    def agregar_dinero(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que 0.")
        self.saldo += cantidad

    def transferir_dinero(self, destinatario, cantidad):
        if not self.cuenta_corriente or not destinatario.cuenta_corriente:
            raise ValueError("Ambos deben tener cuenta corriente.")
        self.retirar_dinero(cantidad)
        destinatario.agregar_dinero(cantidad)

# 36. Crea una función llamada procesar_texto
# - Procesa un texto según la opción especificada: contar_palabras, reemplazar_palabras o eliminar_palabra.
# - Código a seguir:
#       - Crear una función contar_palabras que cuente el número de veces que aparece cada palabra en el texto y devuelva un diccionario.
#       - Crear una función reemplazar_palabras para sustituir una palabra_original por una palabra_nueva en el texto y devolver el texto modificado.
#       - Crear una función eliminar_palabra que elimine una palabra del texto y devuelva el texto sin ella.
#       - Crear la función procesar_texto que reciba un texto, una opción ("contar", "reemplazar", "eliminar") y un número variable de argumentos según la opción elegida.
#       - Caso de uso:
#               - Verificar el funcionamiento completo de procesar_texto.
def contar_palabras(texto):
    conteo = {}
    palabras = texto.split()
    for p in palabras:
        conteo[p] = conteo.get(p, 0) + 1
    return conteo

def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    return texto.replace(palabra_original, palabra_nueva)

def eliminar_palabra(texto, palabra):
    palabras = texto.split()
    nuevas = []
    for p in palabras:
        if p != palabra:
            nuevas.append(p)
    return " ".join(nuevas)

def procesar_texto(texto, opcion, *args):
    opcion = opcion.lower()

    if opcion == "contar":
        return contar_palabras(texto)
    
    elif opcion == "reemplazar":
        if len(args) != 2:
            raise ValueError("Para reemplazar necesitas: palabra_original, palabra_nueva")
        return reemplazar_palabras(texto, args[0], args[1])
    
    elif opcion == "eliminar":
        if len(args) != 1:
            raise ValueError("Para eliminar necesitas: palabra")
        return eliminar_palabra(texto, args[0])
    
    else:
        raise ValueError("Opción inválida: Usa: contar / reemplazar / eliminar")

# 37. Genera un programa que nos indique si es de noche, de día o de tarde según la hora proporcionada por el usuario.
def programar_dia_tarde_noche():
    try:
        hora = int(input("Introduce la hora (0-23): "))
        if hora < 0 or hora > 23:
            raise ValueError
    except ValueError:
        print("Hora inválida.")
        return
    
    if hora >= 6 and hora < 13:
        print("Es de día.")
    elif hora >= 13 and hora < 20:
        print("Es de tarde.")
    else:
        print("Es de noche.")

# 38. Escribe un programa que determine qué calificación en texto tiene un alumno según su calificación numérica.
# - Reglas:
#         0 - 69: insuficiente
#         70 - 79: bien
#         80 - 89: muy bien
#         90 - 100: excelente
def calificacion_texto(nota):
    if nota < 0 or nota > 100:
        raise ValueError("Nota fuera de rango.")
    if nota <= 69:
        return "insuficiente"
    elif nota <=79:
        return "bien"
    elif nota <= 89:
        return "muy bien"
    else:
        return "excelente"

# 39. Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos necesarios para calcular el área de la figura).
def area_figura(figura, datos):
    figura = figura.lower()

    if figura == "rectangulo":
        base, altura = datos
        return base * altura
    
    elif figura == "circulo":
        radio = datos[0]
        pi = 3.141592653589793
        return pi * radio * radio
    
    elif figura == "triangulo":
        base, altura = datos
        return (base * altura) / 2
    
    else: 
        raise ValueError("Figura inválida (rectángulo/circulo/triangulo).")
    
# 40. Escribe un programa en Python que utilice condicionales para determinar el monto final de una compra en una tienda en línea, después de aplicar un descuento. El programa debe:
#     a. Solicitar al usuario el precio original de un artículo.
#     b. Preguntar si tiene un cupón de descuento (respuesta sí o no).
#     c. Si la respuesta es sí, solicitar el valor del cupón de descuento.
#     d. Aplicar el descuento al precio original, siempre que el valor del cupón sea válido (mayor a cero).
#     e. Mostrar el precio final de la compra, considerando o no el descuento.
#     f. Usar estructuras de control de flujo (if, elif, else) para llevar a cabo las acciones.
def programa_descuento():
    try:
        precio = float(input("Precio original: "))
        if precio < 0:
            raise ValueError
    except ValueError:
        print("Precio inválido.")
        return
    
    tiene_cupon = input("¿Tienes cupón? (sí/no): ").strip().lower()

    if tiene_cupon == "sí" or tiene_cupon == "si":
        try:
            cupon = float(input("Valor del cupón: "))
            if cupon <= 0:
                print("Cupón inválido. No se aplica descuento.")
                cupon = 0
        except ValueError:
            print("Cupón inválido. No se aplica descuento")
            cupon = 0

        final = precio - cupon
        if final < 0:
            final = 0
    
    else:
        final = precio

    print("Precio final:", round(final, 2))