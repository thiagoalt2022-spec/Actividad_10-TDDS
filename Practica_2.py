<<<<<<< HEAD
import sqlite3

class Alumno:
    def __init__(self, matricula, nombre, edad, id_materia):
        self.matricula = matricula
        self.nombre = nombre
        self.edad = edad
        self.id_materia = id_materia

    def guardar(self):
        conexion = sqlite3.connect("escuela.db")
        cursor = conexion.cursor()
        cursor.execute(
            # Sintaxis en SQL para consultar todos los datos de un solo alumno
            "SELECT * FROM alumnos WHERE matricula = ?", (self.matricula,) 
        )

        if cursor.fetchone():
            print("Ya existe un alumno con esa matricula!")
        else:
            cursor.execute(
                # Sintaxis en SQL para registrar/insertar un alumno en la BDD
                """
                INSERT INTO alumnos (matricula, nombre, edad, id_materia)
                VALUES (?, ?, ?, ?)""", (self.matricula, self.nombre, self.edad, self.id_materia)
            )
            conexion.commit()
            print("Alumno guardado correctamente en la BDD.")
        conexion.close()

def crear_BDD():
    conexion = sqlite3.connect("Escuela.db")
    cursor = conexion.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS materias (
            id_materia INTEGER PRIMARY KEY,
            nombre TEXT
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS alumnos (
            matricula INTEGER PRIMARY KEY,
            nombre TEXT,
            edad INTEGER,
            id_materia INTEGER, 
            FOREIGN KEY (id_materia) REFERENCES materias(id_materia) 
        )
        """
    )
    cursor.execute(
        """
        INSERT OR IGNORE INTO materias 
        VALUES (1, 'Programacion Orientada a Objetos'),
        (2, 'Bases de Datos'), (3, 'Programacion Visual')                
        """
    )
    conexion.commit()
    conexion.close()

def mostrar_alumnos():
    conexion = sqlite3.connect("escuela.db")
    cursor = conexion.cursor()
    cursor.execute(
        """
        SELECT alumnos.matricula, alumnos.nombre, alumnos.edad, materias.nombre
        FROM alumnos
        INNER JOIN materias
        ON alumnos.id_materia = materias.id_materia
        """
    )
    alumnos = cursor.fetchall()
    print("\n--- LISTA DE ALUMNOS ---")
    if alumnos:
        for alumno in alumnos:
            print(alumno)
    else:
        print("No hay alumnos")

    conexion.close()

def buscar_alumno():
    matricula = input("Matricula a buscar: ")
    conexion = sqlite3.connect("escuela.db")
    cursor = conexion.cursor()
    cursor.execute(
        """
        SELECT alumnos.matricula, alumnos.nombre, alumnos.edad, materias.nombre
        FROM alumnos
        INNER JOIN materias ON alumnos.id_materia = materias.id_materia
        WHERE alumnos.matricula = ?
        """, (matricula,)
    )
    alumno = cursor.fetchone()
    if alumno:
        print(f"\nMatricula: {alumno[0]} | Nombre: {alumno[1]} | Edad: {alumno[2]} | Materia: {alumno[3]}")
    else:
        print("No se encontro ningun alumno con esa matricula.")
    conexion.close()

def actualizar_alumno():
    matricula = input("Matricula del alumno a modificar: ")
    conexion = sqlite3.connect("escuela.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM alumnos WHERE matricula = ?", (matricula,))
    if not cursor.fetchone():
        print("No se encontro ningun alumno con esa matricula.")
        conexion.close()
        return
    nuevo_nombre = input("Nuevo nombre: ")
    nueva_edad = int(input("Nueva edad: "))
    print("\nElegir nueva materia:")
    print("1. Programacion Orientada a Objetos")
    print("2. Bases de Datos")
    print("3. Programacion Visual")
    nuevo_id_materia = int(input("Elige la materia: "))
    if nuevo_id_materia not in (1, 2, 3):
        print("Materia no valida.")
        conexion.close()
        return
    cursor.execute(
        """
        UPDATE alumnos SET nombre = ?, edad = ?, id_materia = ?
        WHERE matricula = ?
        """, (nuevo_nombre, nueva_edad, nuevo_id_materia, matricula)
    )
    conexion.commit()
    print("Alumno modificado correctamente.")
    conexion.close()

def eliminar_alumno():
    matricula = input("Matricula del alumno a eliminar: ")
    conexion = sqlite3.connect("escuela.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM alumnos WHERE matricula = ?", (matricula,))
    if not cursor.fetchone():
        print("No se encontro ningun alumno con esa matricula.")
        conexion.close()
        return
    cursor.execute("DELETE FROM alumnos WHERE matricula = ?", (matricula,))
    conexion.commit()
    print("Alumno eliminado correctamente.")
    conexion.close()

# MAIN
crear_BDD()

while True:
    print("\n--- MENU CRUD ---")
    print("1. Registrar alumno")
    print("2. Mostrar alumnos")
    print("3. Buscar alumno")
    print("4. Modificar alumno")
    print("5. Eliminar alumno")
    print("6. Salir")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        matricula = input("Matricula: ")
        nombre = input("Nombre: ")
        edad = int(input("Edad: "))

        print("\nElegir Asignatura: ")
        print("1. Programacion Orientada a Objetos")
        print("2. Bases de Datos")
        print("3. Programacion Visual")

        id_materia = int(input("Elige la materia: "))

        if id_materia in (1, 2, 3):
            alumno = Alumno(matricula, nombre, edad, id_materia)
            alumno.guardar()
        else:
            print("Materia no valida")

    elif opcion == "2":
        mostrar_alumnos()

    elif opcion == "3":
        buscar_alumno()

    elif opcion == "4":
        actualizar_alumno()

    elif opcion == "5":
        eliminar_alumno()

    elif opcion == "6":
        print("Saliendo...")
        break

    else:
=======
import sqlite3

class Alumno:
    def __init__(self, matricula, nombre, edad, id_materia):
        self.matricula = matricula
        self.nombre = nombre
        self.edad = edad
        self.id_materia = id_materia

    def guardar(self):
        conexion = sqlite3.connect("escuela.db")
        cursor = conexion.cursor()
        cursor.execute(
            # Sintaxis en SQL para consultar todos los datos de un solo alumno
            "SELECT * FROM alumnos WHERE matricula = ?", (self.matricula,) 
        )

        if cursor.fetchone():
            print("Ya existe un alumno con esa matricula!")
        else:
            cursor.execute(
                # Sintaxis en SQL para registrar/insertar un alumno en la BDD
                """
                INSERT INTO alumnos (matricula, nombre, edad, id_materia)
                VALUES (?, ?, ?, ?)""", (self.matricula, self.nombre, self.edad, self.id_materia)
            )
            conexion.commit()
            print("Alumno guardado correctamente en la BDD.")
        conexion.close()

def crear_BDD():
    conexion = sqlite3.connect("Escuela.db")
    cursor = conexion.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS materias (
            id_materia INTEGER PRIMARY KEY,
            nombre TEXT
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS alumnos (
            matricula INTEGER PRIMARY KEY,
            nombre TEXT,
            edad INTEGER,
            id_materia INTEGER, 
            FOREIGN KEY (id_materia) REFERENCES materias(id_materia) 
        )
        """
    )
    cursor.execute(
        """
        INSERT OR IGNORE INTO materias 
        VALUES (1, 'Programacion Orientada a Objetos'),
        (2, 'Bases de Datos'), (3, 'Programacion Visual')                
        """
    )
    conexion.commit()
    conexion.close()

def mostrar_alumnos():
    conexion = sqlite3.connect("escuela.db")
    cursor = conexion.cursor()
    cursor.execute(
        """
        SELECT alumnos.matricula, alumnos.nombre, alumnos.edad, materias.nombre
        FROM alumnos
        INNER JOIN materias
        ON alumnos.id_materia = materias.id_materia
        """
    )
    alumnos = cursor.fetchall()
    print("\n--- LISTA DE ALUMNOS ---")
    if alumnos:
        for alumno in alumnos:
            print(alumno)
    else:
        print("No hay alumnos")

    conexion.close()

def buscar_alumno():
    matricula = input("Matricula a buscar: ")
    conexion = sqlite3.connect("escuela.db")
    cursor = conexion.cursor()
    cursor.execute(
        """
        SELECT alumnos.matricula, alumnos.nombre, alumnos.edad, materias.nombre
        FROM alumnos
        INNER JOIN materias ON alumnos.id_materia = materias.id_materia
        WHERE alumnos.matricula = ?
        """, (matricula,)
    )
    alumno = cursor.fetchone()
    if alumno:
        print(f"\nMatricula: {alumno[0]} | Nombre: {alumno[1]} | Edad: {alumno[2]} | Materia: {alumno[3]}")
    else:
        print("No se encontro ningun alumno con esa matricula.")
    conexion.close()

def actualizar_alumno():
    matricula = input("Matricula del alumno a modificar: ")
    conexion = sqlite3.connect("escuela.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM alumnos WHERE matricula = ?", (matricula,))
    if not cursor.fetchone():
        print("No se encontro ningun alumno con esa matricula.")
        conexion.close()
        return
    nuevo_nombre = input("Nuevo nombre: ")
    nueva_edad = int(input("Nueva edad: "))
    print("\nElegir nueva materia:")
    print("1. Programacion Orientada a Objetos")
    print("2. Bases de Datos")
    print("3. Programacion Visual")
    nuevo_id_materia = int(input("Elige la materia: "))
    if nuevo_id_materia not in (1, 2, 3):
        print("Materia no valida.")
        conexion.close()
        return
    cursor.execute(
        """
        UPDATE alumnos SET nombre = ?, edad = ?, id_materia = ?
        WHERE matricula = ?
        """, (nuevo_nombre, nueva_edad, nuevo_id_materia, matricula)
    )
    conexion.commit()
    print("Alumno modificado correctamente.")
    conexion.close()

def eliminar_alumno():
    matricula = input("Matricula del alumno a eliminar: ")
    conexion = sqlite3.connect("escuela.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM alumnos WHERE matricula = ?", (matricula,))
    if not cursor.fetchone():
        print("No se encontro ningun alumno con esa matricula.")
        conexion.close()
        return
    cursor.execute("DELETE FROM alumnos WHERE matricula = ?", (matricula,))
    conexion.commit()
    print("Alumno eliminado correctamente.")
    conexion.close()

# MAIN
crear_BDD()

while True:
    print("\n--- MENU CRUD ---")
    print("1. Registrar alumno")
    print("2. Mostrar alumnos")
    print("3. Buscar alumno")
    print("4. Modificar alumno")
    print("5. Eliminar alumno")
    print("6. Salir")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        matricula = input("Matricula: ")
        nombre = input("Nombre: ")
        edad = int(input("Edad: "))

        print("\nElegir Asignatura: ")
        print("1. Programacion Orientada a Objetos")
        print("2. Bases de Datos")
        print("3. Programacion Visual")

        id_materia = int(input("Elige la materia: "))

        if id_materia in (1, 2, 3):
            alumno = Alumno(matricula, nombre, edad, id_materia)
            alumno.guardar()
        else:
            print("Materia no valida")

    elif opcion == "2":
        mostrar_alumnos()

    elif opcion == "3":
        buscar_alumno()

    elif opcion == "4":
        actualizar_alumno()

    elif opcion == "5":
        eliminar_alumno()

    elif opcion == "6":
        print("Saliendo...")
        break

    else:
>>>>>>> d27b4482b56999d9bf676eace2d084cdc8491ddc
        print("Opcion no existente")