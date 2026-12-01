# Sistema con CRUD SQLite3 de Alumnos
* **Alumno:** Thiago García Ramírez
* **Asginatura:** Taller de Documentación de Software
* **Grupo:** 544

## Descripción del programa

El archivo `Practica_2.py` es una aplicación que administra una base de datos de alumnos, realiza movimientos como registrar, mostrar, buscar, modificar y eliminar alumnos mediante operaciones CRUD (Crear, Leer, Actualizar y Eliminar). Es una aplicación desarrollada en python que funciona de manera local y que se ejecuta unicamente en la consola.


## Funcionamiento

El programa utiliza SQLite3 como componente principal para el funcionamiento de la base de datos almacenandose en un archivo `.db` que el programa crea al momento de ejecutarlo en caso de no tener el archivo. Adicionalmente crea las tablas a partir de clases de `materias` y `alumnos`; Además precarga tres asignaturas base y despliega un menú interactivo en la terminal para administrar registros escolares. El programa gestiona dos tablas relacionadas dentro de SQLite:

| Tabla | Columna | Tipo de Dato | Restricción / Descripción |
| :--- | :--- | :--- | :--- |
| **`materias`** | `id_materia` | `INTEGER` | **PRIMARY KEY.** Identificador único de la asignatura (`1`, `2` o `3`). |
| **`materias`** | `nombre` | `TEXT` | Nombre de la asignatura precargada. |
| **`alumnos`** | `matricula` | `INTEGER` | **PRIMARY KEY.** Número de matrícula único del estudiante. |
| **`alumnos`** | `nombre` | `TEXT` | Nombre completo del alumno. |
| **`alumnos`** | `edad` | `INTEGER` | Edad del alumno. |
| **`alumnos`** | `id_materia` | `INTEGER` | **FOREIGN KEY.** Referencia a `materias(id_materia)`. |


## Requisitos e instalación

### 1. Requisitos del Sistema

* **Sistema Operativo:** Windows, Linux o macOS.
* **Python:** Versión **3.10 o superior**.
* **Librerías:** No requiere instalar dependencias externas con `pip`, ya que utiliza únicamente la librería nativa `sqlite3` incluida en Python. En caso de no tenerla instalada, utilizar el comando `pip install sqlite3`en la terminal para poder instalarla.
* **Git:** Para poder bajarlo, o directamente descargarlo desde la web oficial de Github, en caso de no tener Git; Instalarlo desde este enlace: https://git-scm.com/install/


## Pasos de instalación del programa

1. Descargar el repositorio en la computadora (Utilizando el CMD)

```bash
git clone https://github.com/thiagoalt2022-spec/Actividad_10-TDDS.git
```

2. Comprobar versión de python

```bash
python --version
```


## Ejecución del programa

Para correr el programa, abrir una terminal (Ya sea el de Visual Studio Code o también CMD), y dentro de la carpeta del proyecto ejecutar

**Nota:** cd (RUTA) es para dirigir el CMD para que lea los archivos de la ruta especifica, por ejemplo `cd desktop -> C:\Users\thiag\Desktop>`

```bash
cd (RUTA)
python Practica_2.py
```


## Uso del programa

Al iniciar el programa, se despliega el siguiente menú interactivo del programa. A continuación se proporciona una tabla del funcionamiento del programa con cada opción existente:

| Opción | Acción en el Menú | Función / Método en `Practica_2.py` | Operación CRUD |
| :---: | :--- | :--- | :---: |
| **`1`** | **Registrar alumno** | Instancia `Alumno(matricula, nombre, edad, id_materia)` y ejecuta `alumno.guardar()` | **Create** (Crear) |
| **`2`** | **Mostrar alumnos** | `mostrar_alumnos()` — Consulta todos los registros usando `INNER JOIN` con `materias` | **Read** (Leer) |
| **`3`** | **Buscar alumno** | `buscar_alumno()` — Filtra y muestra un alumno específico por su `matricula` | **Read** (Leer) |
| **`4`** | **Modificar alumno** | `actualizar_alumno()` — Actualiza `nombre`, `edad` e `id_materia` mediante `UPDATE` | **Update** (Actualizar) |
| **`5`** | **Eliminar alumno** | `eliminar_alumno()` — Borra el registro correspondiente a la `matricula` ingresada | **Delete** (Eliminar) |
| **`6`** | **Salir** | Finaliza la ejecución del ciclo `while True` | — |

---

## Funcionamiento

A continuación se proporcionaran capturas de pantalla de cómo funciona el programa.

* **Ejecución del menú principal y registro de alumnos:**
  
  ![Menú Principal y Registro](img/Captura_1.png)

* **Consultas del programa y modificación de registros:**
  
  ![Listado y Actualización](img/Captura_2.png)  
  ![Listado y Actualización](img/Captura_3.png)  
  ![Listado y Actualización](img/Captura_4.png)
  ![Listado y Actualización](img/Captura_5.png)

* **Salir del programa:**
  
![Listado y Actualización](img/Captura_6.png)


## Errores y Soluciones

A continuación se detallan los errores más frecuentes que pueden ocurrir al utilizar o probar el código y cómo resolverlos:

| Error / Situación | Causa en el Código | Solución |
| :--- | :--- | :--- |
| **`ValueError: invalid literal for int()`** | Al registrar o actualizar un alumno se ingresan letras o se deja vacío el campo de **edad** o **materia**, donde el código ejecuta `int(input(...))`. | Ingresa únicamente números enteros válidos cuando el programa solicite la edad o el número de materia (`1`, `2` o `3`). |
| **Diferencia entre `"Escuela.db"` y `"escuela.db"`** | La función `crear_BDD()` crea la conexión con `"Escuela.db"`, mientras que las funciones CRUD conectan con `"escuela.db"`. En sistemas sensibles a mayúsculas (Linux/macOS), se crean dos archivos distintos y marca `no such table: alumnos`. | Unifica el nombre de la base de datos exactamente igual (por ejemplo, `"escuela.db"`) en `crear_BDD()` y en el resto de funciones. |
| **`Ya existe un alumno con esa matricula!`** | Se intentó registrar un alumno con una matrícula que ya existe en la tabla `alumnos` (`PRIMARY KEY`). | Utiliza una matrícula diferente para un registro nuevo o usa la opción **`4` (Modificar alumno)** para editar el existente. |
| **`Materia no valida` / `Materia no valida.`** | Se ingresó un número de asignatura distinto de `1`, `2` o `3`. | Selecciona exclusivamente una de las tres materias disponibles en el menú (`1`, `2` o `3`). |
| **`No se encontro ningun alumno con esa matricula.`** | Se intentó buscar, modificar o eliminar una matrícula que no está registrada en la base de datos. | Verifica las matrículas existentes usando primero la opción **`2` (Mostrar alumnos)**. |

---


