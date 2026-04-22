#-----1------------
# Calcula experiencia
#multiplica_por_2(5)
# Debe retornar: [0, 2, 4, 6, 8, 10]

def multiplica_por_2(numero):
    lista = []
    for i in range(numero + 1):
     lista.append(i * 2)     
    return lista
salida = multiplica_por_2(5)
print(salida)

#------------2---------
# Analiza publicaciones
#suma_y_resta([120, 115])
# Imprime: 235 y retorna: 5

#--------------3----------
# Puntaje ajustado
#sumatoria_menos_longitud([10, 5, 3, 7])
# Suma total = 25, longitud = 4, debe retornar: 21





#---------------4------------------
# Ajusta visualizaciones
#valores_multiplicados_segundo([100, 3, 50, 20])
# Imprime: 4 y retorna: [300, 9, 150, 60]

#valores_multiplicados_segundo([100])
# Imprime: 1 y retorna: []

#------------------5-----------------
# Genera precio fijo
#valor_multiplicado_longitud(5, 2)
# Debe retornar: [10, 10]
#----------------------6------------
#valor_multiplicado_longitud(7, 5)
# Debe retornar: [35, 35, 35, 35, 35]