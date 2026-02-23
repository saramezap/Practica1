import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

#a) Creación de vectores
a=np.array([3.1 , 1 , -0.5, -3.2, 6])
b = np.array([1, 3, 2.2, 5.1, 1])

print("Vector a:", a)
print("Vector b:", b)

#b) Multiplicación escalar 

escalar = np.dot(a, b)

print("Producto escalar a · b:", escalar)

#b) Multiplicación escalar }

multi= a*b
print("Multiplicación escalar:", multi)
#D) Contrucción de matriz 
A = np.array([
    [2, -1, -3],
    [4, 1.5, -2.5],
    [7.3, -0.9, 0.2]
])

print(A)

#e) Obtenga su transpuesta AT 

AT=A.T
print(AT)

#f) Consulta

#np.ones: crea un vector o matriz lleno de unos

matriz_unos = np.ones((3, 3))  # 3 filas, 4 columnas
print("Matriz de unos:")
print(matriz_unos)

#np.raund(): redondea al entero mas cercano
a_raund= np.round(a)
print("Redondeo: ", a_raund)
np.round(a,1) #Para indicar los decimales

#np.ceil(): redondea hacia ARRIBA el entero mas cercano

a_ceil = np.ceil(a)
print("Redondeo hacia arriba):")
print(a_ceil)

#np.floor(): redondea hacia ABAJO el entero mas cercano
a_floor = np.floor(a)
print("Redondeo hacia arriba):")
print(a_floor)

#G) ACCEDER A LA TERCERA COLUMNA DE LA MATRIZ
valor = A[0, 2]
print("El valor de la primera fila, tercera columna es: ", valor)

#h)Segunda fila

f2 = A[1]
print("Segunda fila:",f2)


#i)Dimensiones
dimensiones = A.shape
print("Dimensiones de A:", dimensiones)

#j)Construción de función

# Defino el rango de n
n = np.arange(0, 101)  # rango de 0 a 100

# Calculo y[n]
y = np.sin(np.pi * 0.12 * n)
y2 = np.cos(2 * np.pi * 0.03 * n)
s = y + y2 #Señales sumadas
t = y * y2 #Multiplicacón de señales

# Grafico
#plt.figure(figsize=(10,8))

#plt.subplot(4,1,1)
#plt.stem(n, y)
#plt.title('y[n] = sin(pi * 0.12 * n)')

#plt.subplot(4,1,2)
#plt.stem(n, y2)
#plt.title('y2[n] = cos(2*pi * 0.03 * n)')

#plt.subplot(4,1,3)
#plt.stem(n, s)
#plt.title('s[n] = y[n] + y2[n]')

#plt.subplot(4,1,4)
#plt.stem(n, t)
#plt.title('t[n] = y[n] * y2[n]')

#plt.xlabel('n')
#plt.tight_layout()
#plt.show()
# Graficar ambas señales en la misma figura
# Graficar y y y2
plt.figure(1)  # asignamos figura1 
plt.stem(n, y, linefmt='b-', markerfmt='bo', basefmt='k-', label='y[n] = sin(pi*0.12*n)')
plt.stem(n, y2, linefmt='r-', markerfmt='ro', basefmt='k-', label='y2[n] = cos(2*pi*0.03*n)')

plt.title('Señales  y[n] y y2[n]')
plt.xlabel('n')
plt.ylabel('Amplitud')
plt.legend()
# Graficar s y t
plt.figure(2)  # asignamos figura 2
plt.stem(n, s, linefmt='g-', markerfmt='go', basefmt='k-', label='s[n] = y[n] + y2[n]')
plt.stem(n, t, linefmt='m-', markerfmt='mo', basefmt='k-', label='t[n] = y[n] * y2[n]')

plt.title('Señales s[n] y t[n]')
plt.xlabel('n')
plt.ylabel('Amplitud')
plt.legend()

# Mostramos ambas figuras
plt.show

#PARTE 2:REPASO PANDAS
#Creo diccionario
#notas = {"Juan": 4.5,"Ana": 3.7,"Luis": 5.0,"María": 4.2}
#creo la función
def resumen_notas(diccionario_notas):
    # Convierto diccionario a Serie de Pandas
    serie_notas = pd.Series(diccionario_notas)
    
    # Calculo NOTA(MIN,MAX,MEDIA Y DESVIACIÓN)
    resumen = pd.Series({
        'Minimo': serie_notas.min(),
        'Maximo': serie_notas.max(),
        'Media': serie_notas.mean(),
        'Desviacion': serie_notas.std()
    })
    
    return resumen
notas = {"Juan": 4.5,"Ana": 3.7,"Luis": 5.0,"María": 4.2}
resumen = resumen_notas(notas)
resumen=resumen.round(2)
print(resumen)

#cargo el archivo datos
ruta = r"C:\Users\sara mejia\OneDrive - Universidad de Antioquia\Documentos\LabBiosenales\Practica1\datos.xlsx"
df = pd.read_excel(ruta)

#Para mostrar las primeras filas 
print("Primeras filas: ",df.head())
 
 #Para mostrar las primeras filas 
print("Primeras filas: ",df.head())
print("\nÚltimas filas:",df.tail())

#verifico si la columna existe
if 'Unnamed: 0' in df.columns:
    df = df.drop(columns=['Unnamed: 0'])#para eliminar la columna indicada

df['BMI'] = (df['Weight'] * 0.453592) / (df['Height'] * 0.0254) ** 2

# Muestro el DataFrame completo con todas las columnas
print("\n completo con columna BMI:")
print(df.head())
#Clasifico imc
def categorizar_imc(bmi):
    if bmi < 18.5:
        return 'Bajo peso'
    elif bmi < 25:
        return 'Normal'
    elif bmi < 30:
        return 'Sobrepeso'
    else:
        return 'Obesidad'

df['Categoria_IMC'] = df['BMI'].apply(categorizar_imc)

print("\nDataFrame con categorías:")
print(df[['Weight', 'Height', 'BMI', 'Categoria_IMC']].head())