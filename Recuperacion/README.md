Objetivo del proyecto
Desarrollar un sistema experto sencillo utilizando Python que simule los
conceptos de la programación lógica, tales como hechos, reglas y un motor
de inferencia, con el fin de recomendar un medio de transporte adecuado
según ciertas condiciones del usuario.

El sistema toma decisiones basadas en reglas lógicas y genera una
recomendación final de manera dinámica, sin utilizar estructuras
condicionales directas para cada regla.

Casos utilizados y explicación
Casos de prueba 
*Distancia corta, clima bueno, sin transporte público 
*Distancia media, clima malo, con transporte público 
*Distancia larga, cualquier clima 

Cada caso debe mostrar: 
*Hechos de entrada 
*Regla aplicada 
*Recomendación final

Descripción del la base de conocimiento 
*Distancia del recorrido
*Estado del clima
*Disponibilidad de transporte público

Estos hechos representan el conocimiento inicial que el sistema utiliza
para evaluar las reglas.

Reglas
Las reglas se implementan como objetos independientes que contienen:
*Un nombre descriptivo
*Una condición lógica expresada mediante funciones lambda
*Una conclusión o recomendación final

Las reglas se almacenan en una lista y se evalúan dinámicamente.

Motor de inferencia
El motor de inferencia recibe los hechos y evalúa cada regla en orden.
La primera regla que cumple su condición genera la conclusión final,
simulando el razonamiento lógico de un sistema experto.

Instrucciones para ejecutar el proyecto
Abrir una terminal 
Ejecutar el programa con el comando: python main.py
Seguir las instrucciones en pantalla para ingresar los datos y obtener
la recomendación de transporte.