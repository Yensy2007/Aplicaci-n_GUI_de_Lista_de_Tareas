#  Aplicación GUI de Lista de Tareas

##  Descripción

Este proyecto consiste en el desarrollo de una aplicación de escritorio tipo lista de tareas utilizando Python y Tkinter.  
La aplicación permite al usuario gestionar sus tareas diarias de forma sencilla, incluyendo la posibilidad de agregarlas, marcarlas como completadas y eliminarlas.

Además, se implementa almacenamiento en un archivo JSON, lo que permite conservar la información incluso después de cerrar la aplicación.

---

##  Objetivo

Desarrollar una aplicación GUI funcional que permita:

- Añadir nuevas tareas.
- Visualizar tareas en una lista.
- Marcar tareas como completadas.
- Eliminar tareas individuales o limpiar toda la lista.
- Responder a eventos del usuario (clics y teclado).
- Guardar y cargar datos automáticamente usando JSON.

---

##  Tecnologías Utilizadas

- Python 3
- Tkinter (interfaz gráfica)
- JSON (almacenamiento de datos)

---

##  Funcionalidades

✔ Añadir tareas mediante botón o tecla Enter  
✔ Marcar tareas como completadas (clic o doble clic)  
✔ Eliminar tareas seleccionadas  
✔ Limpiar toda la lista  
✔ Contador de tareas:
- Total
- Pendientes
- Completadas  

✔ Persistencia de datos con archivo `tareas.json`  

---

## Manejo de Eventos

La aplicación responde a distintos eventos del usuario:

- Click en botón → Ejecuta acciones (añadir, eliminar, completar)
- Tecla Enter → Añade una nueva tarea
- Doble clic → Marca una tarea como completada
- Cierre de ventana → Guarda automáticamente las tareas

---

##  Interfaz

La interfaz incluye:

- Campo de entrada (Entry)
- Lista de tareas (Listbox + Scrollbar)
- Botones de acción
- Contador de estado

Diseñada para ser clara, organizada y fácil de usar.


