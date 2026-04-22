# Funciones y parámetros por defecto

def buenos_dias(nombre="alegría", cantidad=1):
    print(("Buenos días " + nombre + " ") * cantidad)

buenos_dias()                               # Salida: Buenos días alegría 
buenos_dias("al amor")                      # Salida: Buenos días al amor 
buenos_dias(nombre="a la vida")             # Salida: Buenos días a la vida 
buenos_dias(cantidad=3)                     # Salida: Buenos días alegría Buenos días alegría Buenos días alegría 
buenos_dias(nombre="señor Sol", cantidad=2) # Salida: Buenos días señor Sol Buenos días señor Sol 

# El orden no importa si se especifican los nombres
buenos_dias(cantidad=3, nombre="para vos")  # Salida: Buenos días para vos (x3)

# 1. Retorno simple
def total_logros_desbloqueados():
    return 7

print(total_logros_desbloqueados())
# Variables | Valores!
# (ninguna) | 
# Salida: 7

# 2. Retorno de mensajes
def mensajes_en_chat():
    return 2450

print(mensajes_en_chat())
# Variables | Valores!
# (ninguna) | 
# Salida: 2450 

# 3. Error por función no definida
# print(cantidad_de_dias_en_el_anio() + mensajes_en_chat()) 
# Salida: NameError (la función no existe)

# 4. El primer return finaliza la función
def temporada_rango_especial():
    return 2022
    return 2021  # Nunca se ejecuta

print(temporada_rango_especial())
# Salida: 2022

# 5. Código después del return
def total_playlists():
    return 12
    print(15) # Nunca se ejecuta

print(total_playlists())
# Salida: 12

# 6. Función sin return (retorna None por defecto)
def episodios_serie_favorita():
    print(24)

x = episodios_serie_favorita()
print(x)
# Variables | Valores!
# x         | None
# Salida: 24 (del print interno) y luego None (del valor de x)

# 7. Error al operar con None
def suma_puntos(a, b):
    print(a + b)

# print(suma_puntos(10, 5) + suma_puntos(4, 3)) 
# Variables | Valores!
# a         | 10, 4
# b         | 5, 3
# Salida: 15, 7 y luego Error (No se puede sumar None + None)

# 8. Concatenación inversa
def combinar_tags(tag1, tag2):
    return str(tag2) + str(tag1)

print(combinar_tags("#Verano", "#Diversión"))
# Variables | Valores!
# tag1      | #Verano
# tag2      | #Diversión
# Salida: #Diversión#Verano

# 9. Lógica condicional con return
def conteo_reproducciones_video():
    a = 560000
    print(a)
    if a < 180000:
        return 33
    else:
        return 46
    return 21 # Inalcanzable

print(conteo_reproducciones_video())
# Variables | Valores!
# a         | 560000
# Salida: 560000 (del print) y luego 46 (del return)

# 10. Comparaciones y sumas de retornos
def duracion_suscripcion(a, b):
    if a < b:
        return 365
    else:
        return 12
    return 52

print(duracion_suscripcion(1, 3))
print(duracion_suscripcion(7, 4))
print(duracion_suscripcion(7, 4) + duracion_suscripcion(1, 3))
# Salida: 365, 12, 377 (12 + 365)

# 11. El return corta la ejecución
def suma_propinas(a, b):
    return a + b
    return 157 # Nunca se ejecuta

print(suma_propinas(3, 4))
# Salida: 7

# 12. Ámbito (Scope) Local vs Global
horas_de_juego = 150

def mostrar_horas_local():
    horas_de_juego = 350
    print(horas_de_juego)

print(horas_de_juego)       # 150
mostrar_horas_local()       # 350
print(horas_de_juego)       # 150 (La global no cambió)

# 13. Reasignación de Global mediante Retorno
horas_de_juego = 150

def obtener_horas_local():
    horas_de_juego = 350
    return horas_de_juego

horas_de_juego = obtener_horas_local()
print(horas_de_juego)       
# Variables      | Valores!
# horas_de_juego | 150 -> 350
# Salida: 350

# 14. Llamadas entre funciones
def mostrar_seguidores():
    print("Seguidores: 300")
    mostrar_likes()
    print("Finalizando conteo")

def mostrar_likes():
    print("Likes: 120")

mostrar_seguidores()
# Salida: 
# Seguidores: 300
# Likes: 120
# Finalizando conteo

# 15. Flujo de datos complejo
def mostrar_reproducciones():
    print("Reproducciones: 5000")
    a = calcular_incremento()
    print(a)
    return 4

def calcular_incremento():
    print("Incremento calculado: ")
    return 1

b = mostrar_reproducciones()
print(b)
# Variables | Valores!
# a         | 1
# b         | 4
# Salida: 
# Reproducciones: 5000
# Incremento calculado: 
# ,1,4
# 