import numpy as np
import streamlit as st
import pandas as pd

st.write(''' Predicción de costos  ''') #Titulo es predicción de peso
st.image("costo.jpeg", caption="Predicción del costo de una actividad.") #inserta la imagen, el otro texto es el pie de figura

st.header('Datos personales') #Encabezado
#se crea una función
def user_input_features():
  # Entrada de datos
  Presupuesto= st.number_input('Presupuesto:', min_value=0, max_value=100000, value = 0, step = 1) #value es el valor que aparece por default
  Tiempo= st.number_input('Tiempo invertido [min]:',  min_value=0, max_value=3600, value = 0, step = 1)
  Tipo= st.number_input('Tipo de actividad 1=Alimento/salud, 2=Ahorro/inversión, 3=Ejercicio/Deporte, 4=Entretenimiento/Ocio, 5=Académico, 6=Transporte:', min_value=1, max_value=6, value = 1, step = 1)
  Momento= st.number_input('Momento 1=mañana 2=tarde 3=noche :', min_value=1, max_value=3, value = 1, step = 1)
  Personas= st.number_input('Número de personas:', min_value=1, max_value=10, value = 1, step = 1)

#Agregamos nuestro conjunto de datos y sus nombres de columna deben ser iguales a las del archivo
  user_input_data = {'Presupuesto':Presupuesto,
                     'Tiempo invertido [min]':Tiempo,
                     'Tipo':Tipo,
                     'Momento':Momento,
                     'Personas':Personas
                     }
#esta linea convierte el conjunto de datos en un dataframe
  features = pd.DataFrame(user_input_data, index=[0])

  return features

df = user_input_features()
datos =  pd.read_csv('datos_aldo_app.csv', encoding='latin-1')
X = datos.drop(columns='Costo')
y = datos['Costo']

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=1615252)
LR = LinearRegression()
LR.fit(X_train,y_train)

b1 = LR.coef_
b0 = LR.intercept_
prediccion = b0 + b1[0]*df['Presupuesto'] + b1[1]*df['Tiempo invertido [min]'] + b1[2]*df['Tipo'] + b1[3]*df['Momento']+b1[4]*df['Personas']

st.subheader('Costo estimado')
st.write('Costo es:', prediccion)
