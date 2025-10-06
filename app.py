from datetime import datetime, timedelta
from typing import Optional, List
import os

# ==================== ESTRUCTURAS DE DATOS ====================

class Nodo:
    """Nodo para listas enlazadas"""
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class ListaEnlazada:
    """Implementación de lista enlazada"""
    def __init__(self):
        self.cabeza = None
        self.tamanio = 0
    
    def agregar(self, dato):
        """Agrega elemento al final de la lista"""
        nuevo_nodo = Nodo(dato)
        if not self.cabeza:
            self.cabeza = nuevo_nodo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo_nodo
        self.tamanio += 1
    
    def eliminar(self, criterio):
        """Elimina elemento que cumple criterio"""
        if not self.cabeza:
            return False
        
        if criterio(self.cabeza.dato):
            self.cabeza = self.cabeza.siguiente
            self.tamanio -= 1
            return True
        
        actual = self.cabeza
        while actual.siguiente:
            if criterio(actual.siguiente.dato):
                actual.siguiente = actual.siguiente.siguiente
                self.tamanio -= 1
                return True
            actual = actual.siguiente
        return False
    
    def buscar(self, criterio):
        """Busca elemento que cumple criterio"""
        actual = self.cabeza
        while actual:
            if criterio(actual.dato):
                return actual.dato
            actual = actual.siguiente
        return None
    
    def listar(self):
        """Retorna lista con todos los elementos"""
        elementos = []
        actual = self.cabeza
        while actual:
            elementos.append(actual.dato)
            actual = actual.siguiente
        return elementos
    
    def esta_vacia(self):
        return self.cabeza is None

class Pila:
    """Implementación de pila (LIFO)"""
    def __init__(self, capacidad=50):
        self.items = []
        self.capacidad = capacidad
    
    def apilar(self, item):
        """Agrega elemento al tope"""
        if len(self.items) >= self.capacidad:
            self.items.pop(0)  # Elimina el más antiguo
        self.items.append(item)
    
    def desapilar(self):
        """Elimina y retorna elemento del tope"""
        if not self.esta_vacia():
            return self.items.pop()
        return None
    
    def tope(self):
        """Retorna elemento del tope sin eliminarlo"""
        if not self.esta_vacia():
            return self.items[-1]
        return None
    
    def esta_vacia(self):
        return len(self.items) == 0
    
    def listar(self):
        """Retorna lista de elementos (del más reciente al más antiguo)"""
        return self.items[::-1]

class Cola:
    """Implementación de cola (FIFO)"""
    def __init__(self):
        self.items = []
    
    def encolar(self, item):
        """Agrega elemento al final"""
        self.items.append(item)
    
    def desencolar(self):
        """Elimina y retorna elemento del frente"""
        if not self.esta_vacia():
            return self.items.pop(0)
        return None
    
    def frente(self):
        """Retorna elemento del frente sin eliminarlo"""
        if not self.esta_vacia():
            return self.items[0]
        return None
    
    def esta_vacia(self):
        return len(self.items) == 0
    
    def listar(self):
        """Retorna lista de elementos"""
        return self.items.copy()

# ==================== CLASES DE ENTIDAD ====================

class Libro:
    """Clase para representar un libro"""
    def __init__(self, isbn, titulo, autor, editorial, anio, categoria, copias=1):
        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor
        self.editorial = editorial
        self.anio = anio
        self.categoria = categoria
        self.copias_totales = copias
        self.copias_disponibles = copias
    
    def __str__(self):
        return f"{self.titulo} - {self.autor} [{self.isbn}] ({self.copias_disponibles}/{self.copias_totales} disponibles)"
    
    def esta_disponible(self):
        return self.copias_disponibles > 0

class Usuario:
    """Clase para representar un usuario"""
    def __init__(self, id_usuario, nombre, documento, direccion, telefono, email):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.documento = documento
        self.direccion = direccion
        self.telefono = telefono
        self.email = email
        self.fecha_registro = datetime.now()
        self.activo = True
        self.prestamos_activos = 0
    
    def __str__(self):
        estado = "Activo" if self.activo else "Inactivo"
        return f"{self.nombre} - ID: {self.id_usuario} ({estado}) - Préstamos: {self.prestamos_activos}"

class Prestamo:
    """Clase para representar un préstamo"""
    def __init__(self, id_prestamo, usuario, libro, dias_prestamo=14):
        self.id_prestamo = id_prestamo
        self.usuario = usuario
        self.libro = libro
        self.fecha_prestamo = datetime.now()
        self.fecha_vencimiento = datetime.now() + timedelta(days=dias_prestamo)
        self.fecha_devolucion = None
        self.estado = "Activo"  # Activo, Vencido, Devuelto
    
    def __str__(self):
        dias_restantes = (self.fecha_vencimiento - datetime.now()).days
        return f"Préstamo #{self.id_prestamo} - {self.libro.titulo} - Usuario: {self.usuario.nombre} - Vence en: {dias_restantes} días"
    
    def esta_vencido(self):
        return datetime.now() > self.fecha_vencimiento and self.estado == "Activo"
    
    def calcular_multa(self):
        """Calcula multa por días de retraso ($1000 por día)"""
        if self.esta_vencido():
            dias_retraso = (datetime.now() - self.fecha_vencimiento).days
            return dias_retraso * 1000
        return 0

class Operacion:
    """Clase para registrar operaciones en el historial"""
    def __init__(self, tipo, descripcion):
        self.tipo = tipo
        self.descripcion = descripcion
        self.fecha_hora = datetime.now()
    
    def __str__(self):
        return f"[{self.fecha_hora.strftime('%Y-%m-%d %H:%M:%S')}] {self.tipo}: {self.descripcion}"

# ==================== GESTORES DEL SISTEMA ====================

class GestorLibros:
    """Gestor para operaciones con libros"""
    def __init__(self):
        self.catalogo = ListaEnlazada()
        self.contador_isbn = 1000
    
    def agregar_libro(self, titulo, autor, editorial, anio, categoria, copias=1):
        """Agrega un nuevo libro al catálogo"""
        isbn = f"978-{self.contador_isbn}"
        self.contador_isbn += 1
        libro = Libro(isbn, titulo, autor, editorial, anio, categoria, copias)
        self.catalogo.agregar(libro)
        return libro
    
    def buscar_por_isbn(self, isbn):
        """Busca libro por ISBN"""
        return self.catalogo.buscar(lambda l: l.isbn == isbn)
    
    def buscar_por_titulo(self, titulo):
        """Busca libros por título (parcial)"""
        libros = self.catalogo.listar()
        return [l for l in libros if titulo.lower() in l.titulo.lower()]
    
    def buscar_por_autor(self, autor):
        """Busca libros por autor (parcial)"""
        libros = self.catalogo.listar()
        return [l for l in libros if autor.lower() in l.autor.lower()]
    
    def eliminar_libro(self, isbn):
        """Elimina un libro del catálogo"""
        return self.catalogo.eliminar(lambda l: l.isbn == isbn)
    
    def listar_todos(self):
        """Lista todos los libros"""
        return self.catalogo.listar()
    
    def listar_disponibles(self):
        """Lista solo libros disponibles"""
        return [l for l in self.catalogo.listar() if l.esta_disponible()]

class GestorUsuarios:
    """Gestor para operaciones con usuarios"""
    def __init__(self):
        self.usuarios = ListaEnlazada()
        self.contador_id = 1000
    
    def registrar_usuario(self, nombre, documento, direccion, telefono, email):
        """Registra un nuevo usuario"""
        id_usuario = self.contador_id
        self.contador_id += 1
        usuario = Usuario(id_usuario, nombre, documento, direccion, telefono, email)
        self.usuarios.agregar(usuario)
        return usuario
    
    def buscar_por_id(self, id_usuario):
        """Busca usuario por ID"""
        return self.usuarios.buscar(lambda u: u.id_usuario == id_usuario)
    
    def buscar_por_documento(self, documento):
        """Busca usuario por documento"""
        return self.usuarios.buscar(lambda u: u.documento == documento)
    
    def listar_todos(self):
        """Lista todos los usuarios"""
        return self.usuarios.listar()
    
    def desactivar_usuario(self, id_usuario):
        """Desactiva un usuario"""
        usuario = self.buscar_por_id(id_usuario)
        if usuario:
            usuario.activo = False
            return True
        return False

class GestorPrestamos:
    """Gestor para operaciones de préstamos"""
    def __init__(self):
        self.prestamos_activos = ListaEnlazada()
        self.listas_espera = {}  # ISBN -> Cola de usuarios
        self.contador_prestamo = 1
    
    def registrar_prestamo(self, usuario, libro, dias=14):
        """Registra un nuevo préstamo"""
        if not libro.esta_disponible():
            return None, "Libro no disponible"
        
        if not usuario.activo:
            return None, "Usuario inactivo"
        
        id_prestamo = self.contador_prestamo
        self.contador_prestamo += 1
        prestamo = Prestamo(id_prestamo, usuario, libro, dias)
        
        self.prestamos_activos.agregar(prestamo)
        libro.copias_disponibles -= 1
        usuario.prestamos_activos += 1
        
        return prestamo, "Préstamo registrado exitosamente"
    
    def registrar_devolucion(self, id_prestamo):
        """Registra la devolución de un libro"""
        prestamo = self.prestamos_activos.buscar(lambda p: p.id_prestamo == id_prestamo)
        
        if not prestamo:
            return None, "Préstamo no encontrado"
        
        prestamo.fecha_devolucion = datetime.now()
        prestamo.estado = "Devuelto"
        prestamo.libro.copias_disponibles += 1
        prestamo.usuario.prestamos_activos -= 1
        
        multa = prestamo.calcular_multa()
        
        # Eliminar de préstamos activos
        self.prestamos_activos.eliminar(lambda p: p.id_prestamo == id_prestamo)
        
        # Notificar a lista de espera
        isbn = prestamo.libro.isbn
        if isbn in self.listas_espera and not self.listas_espera[isbn].esta_vacia():
            siguiente_usuario = self.listas_espera[isbn].frente()
            mensaje_espera = f"El libro '{prestamo.libro.titulo}' está disponible para {siguiente_usuario.nombre}"
        else:
            mensaje_espera = None
        
        return prestamo, multa, mensaje_espera
    
    def agregar_a_lista_espera(self, usuario, libro):
        """Agrega usuario a lista de espera de un libro"""
        if libro.isbn not in self.listas_espera:
            self.listas_espera[libro.isbn] = Cola()
        
        self.listas_espera[libro.isbn].encolar(usuario)
        posicion = len(self.listas_espera[libro.isbn].listar())
        return f"Usuario agregado a lista de espera. Posición: {posicion}"
    
    def listar_prestamos_activos(self):
        """Lista todos los préstamos activos"""
        return self.prestamos_activos.listar()
    
    def listar_prestamos_usuario(self, usuario):
        """Lista préstamos activos de un usuario específico"""
        prestamos = self.prestamos_activos.listar()
        return [p for p in prestamos if p.usuario.id_usuario == usuario.id_usuario]
    
    def listar_prestamos_vencidos(self):
        """Lista préstamos vencidos"""
        prestamos = self.prestamos_activos.listar()
        return [p for p in prestamos if p.esta_vencido()]

class SistemaBiblioteca:
    """Sistema principal que integra todos los gestores"""
    def __init__(self):
        self.gestor_libros = GestorLibros()
        self.gestor_usuarios = GestorUsuarios()
        self.gestor_prestamos = GestorPrestamos()
        self.historial = Pila(capacidad=50)
        self.inicializar_datos_prueba()
    
    def inicializar_datos_prueba(self):
        """Inicializa el sistema con datos de prueba"""
        # Agregar libros de prueba
        libros_prueba = [
            ("Cien Años de Soledad", "Gabriel García Márquez", "Sudamericana", 1967, "Ficción", 3),
            ("El Principito", "Antoine de Saint-Exupéry", "Gallimard", 1943, "Infantil", 2),
            ("Don Quijote de la Mancha", "Miguel de Cervantes", "Francisco de Robles", 1605, "Clásico", 2),
            ("1984", "George Orwell", "Secker & Warburg", 1949, "Ciencia Ficción", 4),
            ("Crónica de una Muerte Anunciada", "Gabriel García Márquez", "Oveja Negra", 1981, "Ficción", 2),
        ]
        
        for libro_data in libros_prueba:
            self.gestor_libros.agregar_libro(*libro_data)
        
        # Agregar usuarios de prueba
        usuarios_prueba = [
            ("Juan Pérez", "123456789", "Calle 10 #20-30", "3001234567", "juan@email.com"),
            ("María González", "987654321", "Carrera 15 #30-40", "3109876543", "maria@email.com"),
            ("Carlos Rodríguez", "456789123", "Avenida 20 #50-60", "3207654321", "carlos@email.com"),
        ]
        
        for usuario_data in usuarios_prueba:
            self.gestor_usuarios.registrar_usuario(*usuario_data)
    
    def registrar_operacion(self, tipo, descripcion):
        """Registra una operación en el historial"""
        operacion = Operacion(tipo, descripcion)
        self.historial.apilar(operacion)
    
    def limpiar_pantalla(self):
        """Limpia la consola"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def pausar(self):
        """Pausa la ejecución hasta que el usuario presione Enter"""
        input("\nPresione Enter para continuar...")

# ==================== INTERFAZ DE USUARIO ====================

def mostrar_menu_principal():
    """Muestra el menú principal del sistema"""
    print("\n" + "="*60)
    print("    SISTEMA DE GESTIÓN DE BIBLIOTECA".center(60))
    print("="*60)
    print("\n1. Gestión de Libros")
    print("2. Gestión de Usuarios")
    print("3. Préstamos y Devoluciones")
    print("4. Consultas y Reportes")
    print("5. Historial de Operaciones")
    print("6. Salir")
    print("\n" + "-"*60)

def menu_gestion_libros(sistema):
    """Menú de gestión de libros"""
    while True:
        sistema.limpiar_pantalla()
        print("\n" + "="*60)
        print("    GESTIÓN DE LIBROS".center(60))
        print("="*60)
        print("\n1. Agregar nuevo libro")
        print("2. Buscar libro")
        print("3. Listar todos los libros")
        print("4. Listar libros disponibles")
        print("5. Eliminar libro")
        print("6. Volver al menú principal")
        print("\n" + "-"*60)
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            print("\n--- AGREGAR NUEVO LIBRO ---")
            titulo = input("Título: ")
            autor = input("Autor: ")
            editorial = input("Editorial: ")
            anio = input("Año de publicación: ")
            categoria = input("Categoría: ")
            copias = int(input("Número de copias: "))
            
            libro = sistema.gestor_libros.agregar_libro(titulo, autor, editorial, anio, categoria, copias)
            sistema.registrar_operacion("AGREGAR_LIBRO", f"Agregado: {libro.titulo} [{libro.isbn}]")
            print(f"\n✓ Libro agregado exitosamente. ISBN: {libro.isbn}")
            sistema.pausar()
        
        elif opcion == "2":
            print("\n--- BUSCAR LIBRO ---")
            print("1. Buscar por ISBN")
            print("2. Buscar por título")
            print("3. Buscar por autor")
            criterio = input("\nSeleccione criterio: ")
            
            if criterio == "1":
                isbn = input("Ingrese ISBN: ")
                libro = sistema.gestor_libros.buscar_por_isbn(isbn)
                if libro:
                    print(f"\n✓ Libro encontrado:\n{libro}")
                else:
                    print("\n✗ Libro no encontrado")
            
            elif criterio == "2":
                titulo = input("Ingrese título (parcial): ")
                libros = sistema.gestor_libros.buscar_por_titulo(titulo)
                if libros:
                    print(f"\n✓ Se encontraron {len(libros)} libro(s):")
                    for libro in libros:
                        print(f"  - {libro}")
                else:
                    print("\n✗ No se encontraron libros")
            
            elif criterio == "3":
                autor = input("Ingrese autor (parcial): ")
                libros = sistema.gestor_libros.buscar_por_autor(autor)
                if libros:
                    print(f"\n✓ Se encontraron {len(libros)} libro(s):")
                    for libro in libros:
                        print(f"  - {libro}")
                else:
                    print("\n✗ No se encontraron libros")
            
            sistema.pausar()
        
        elif opcion == "3":
            libros = sistema.gestor_libros.listar_todos()
            print(f"\n--- CATÁLOGO COMPLETO ({len(libros)} libros) ---")
            for libro in libros:
                print(f"\n{libro}")
                print(f"  Editorial: {libro.editorial} | Año: {libro.anio} | Categoría: {libro.categoria}")
            sistema.pausar()
        
        elif opcion == "4":
            libros = sistema.gestor_libros.listar_disponibles()
            print(f"\n--- LIBROS DISPONIBLES ({len(libros)} libros) ---")
            for libro in libros:
                print(f"  - {libro}")
            sistema.pausar()
        
        elif opcion == "5":
            isbn = input("\nIngrese ISBN del libro a eliminar: ")
            if sistema.gestor_libros.eliminar_libro(isbn):
                sistema.registrar_operacion("ELIMINAR_LIBRO", f"Eliminado libro ISBN: {isbn}")
                print("\n✓ Libro eliminado exitosamente")
            else:
                print("\n✗ Libro no encontrado")
            sistema.pausar()
        
        elif opcion == "6":
            break

def menu_gestion_usuarios(sistema):
    """Menú de gestión de usuarios"""
    while True:
        sistema.limpiar_pantalla()
        print("\n" + "="*60)
        print("    GESTIÓN DE USUARIOS".center(60))
        print("="*60)
        print("\n1. Registrar nuevo usuario")
        print("2. Buscar usuario")
        print("3. Listar todos los usuarios")
        print("4. Desactivar usuario")
        print("5. Volver al menú principal")
        print("\n" + "-"*60)
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            print("\n--- REGISTRAR NUEVO USUARIO ---")
            nombre = input("Nombre completo: ")
            documento = input("Documento de identidad: ")
            direccion = input("Dirección: ")
            telefono = input("Teléfono: ")
            email = input("Email: ")
            
            usuario = sistema.gestor_usuarios.registrar_usuario(nombre, documento, direccion, telefono, email)
            sistema.registrar_operacion("REGISTRAR_USUARIO", f"Registrado: {usuario.nombre} [ID: {usuario.id_usuario}]")
            print(f"\n✓ Usuario registrado exitosamente. ID: {usuario.id_usuario}")
            sistema.pausar()
        
        elif opcion == "2":
            print("\n--- BUSCAR USUARIO ---")
            print("1. Buscar por ID")
            print("2. Buscar por documento")
            criterio = input("\nSeleccione criterio: ")
            
            if criterio == "1":
                id_usuario = int(input("Ingrese ID: "))
                usuario = sistema.gestor_usuarios.buscar_por_id(id_usuario)
            elif criterio == "2":
                documento = input("Ingrese documento: ")
                usuario = sistema.gestor_usuarios.buscar_por_documento(documento)
            else:
                usuario = None
            
            if usuario:
                print(f"\n✓ Usuario encontrado:")
                print(f"  {usuario}")
                print(f"  Documento: {usuario.documento}")
                print(f"  Dirección: {usuario.direccion}")
                print(f"  Teléfono: {usuario.telefono}")
                print(f"  Email: {usuario.email}")
                print(f"  Registrado: {usuario.fecha_registro.strftime('%Y-%m-%d')}")
            else:
                print("\n✗ Usuario no encontrado")
            sistema.pausar()
        
        elif opcion == "3":
            usuarios = sistema.gestor_usuarios.listar_todos()
            print(f"\n--- TODOS LOS USUARIOS ({len(usuarios)} usuarios) ---")
            for usuario in usuarios:
                print(f"  - {usuario}")
            sistema.pausar()
        
        elif opcion == "4":
            id_usuario = int(input("\nIngrese ID del usuario a desactivar: "))
            if sistema.gestor_usuarios.desactivar_usuario(id_usuario):
                sistema.registrar_operacion("DESACTIVAR_USUARIO", f"Desactivado usuario ID: {id_usuario}")
                print("\n✓ Usuario desactivado exitosamente")
            else:
                print("\n✗ Usuario no encontrado")
            sistema.pausar()
        
        elif opcion == "5":
            break

def menu_prestamos(sistema):
    """Menú de préstamos y devoluciones"""
    while True:
        sistema.limpiar_pantalla()
        print("\n" + "="*60)
        print("    PRÉSTAMOS Y DEVOLUCIONES".center(60))
        print("="*60)
        print("\n1. Registrar préstamo")
        print("2. Registrar devolución")
        print("3. Listar préstamos activos")
        print("4. Listar préstamos vencidos")
        print("5. Agregar a lista de espera")
        print("6. Volver al menú principal")
        print("\n" + "-"*60)
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            print("\n--- REGISTRAR PRÉSTAMO ---")
            id_usuario = int(input("ID del usuario: "))
            isbn = input("ISBN del libro: ")
            
            usuario = sistema.gestor_usuarios.buscar_por_id(id_usuario)
            libro = sistema.gestor_libros.buscar_por_isbn(isbn)
            
            if not usuario:
                print("\n✗ Usuario no encontrado")
            elif not libro:
                print("\n✗ Libro no encontrado")
            else:
                prestamo, mensaje = sistema.gestor_prestamos.registrar_prestamo(usuario, libro)
                if prestamo:
                    sistema.registrar_operacion("PRÉSTAMO", f"{usuario.nombre} - {libro.titulo}")
                    print(f"\n✓ {mensaje}")
                    print(f"  Préstamo #{prestamo.id_prestamo}")
                    print(f"  Vencimiento: {prestamo.fecha_vencimiento.strftime('%Y-%m-%d')}")
                else:
                    print(f"\n✗ {mensaje}")
            sistema.pausar()
        
        elif opcion == "2":
            print("\n--- REGISTRAR DEVOLUCIÓN ---")
            id_prestamo = int(input("ID del préstamo: "))
            
            resultado = sistema.gestor_prestamos.registrar_devolucion(id_prestamo)
            if resultado[0]:
                prestamo, multa, mensaje_espera = resultado
                sistema.registrar_operacion("DEVOLUCIÓN", f"Préstamo #{id_prestamo} - {prestamo.libro.titulo}")
                print(f"\n✓ Devolución registrada exitosamente")
                if multa > 0:
                    print(f"  ⚠ Multa por retraso: ${multa:,.0f}")
                else:
                    print(f"  Sin multas")
                if mensaje_espera:
                    print(f"  📢 {mensaje_espera}")
            else:
                print(f"\n✗ {resultado[1]}")
            sistema.pausar()
        
        elif opcion == "3":
            prestamos = sistema.gestor_prestamos.listar_prestamos_activos()
            print(f"\n--- PRÉSTAMOS ACTIVOS ({len(prestamos)} préstamos) ---")
            for prestamo in prestamos:
                print(f"\n  {prestamo}")
                if prestamo.esta_vencido():
                    print(f"    ⚠ VENCIDO - Multa: ${prestamo.calcular_multa():,.0f}")
            sistema.pausar()
        
        elif opcion == "4":
            prestamos = sistema.gestor_prestamos.listar_prestamos_vencidos()
            print(f"\n--- PRÉSTAMOS VENCIDOS ({len(prestamos)} préstamos) ---")
            for prestamo in prestamos:
                print(f"\n  {prestamo}")
                print(f"    Multa acumulada: ${prestamo.calcular_multa():,.0f}")
            sistema.pausar()
        
        elif opcion == "5":
            print("\n--- AGREGAR A LISTA DE ESPERA ---")
            id_usuario = int(input("ID del usuario: "))
            isbn = input("ISBN del libro: ")
            
            usuario = sistema.gestor_usuarios.buscar_por_id(id_usuario)
            libro = sistema.gestor_libros.buscar_por_isbn(isbn)
            
            if not usuario:
                print("\n✗ Usuario no encontrado")
            elif not libro:
                print("\n✗ Libro no encontrado")
            else:
                mensaje = sistema.gestor_prestamos.agregar_a_lista_espera(usuario, libro)
                sistema.registrar_operacion("LISTA_ESPERA", f"{usuario.nombre} - {libro.titulo}")
                print(f"\n✓ {mensaje}")
            sistema.pausar()
        
        elif opcion == "6":
            break

def menu_consultas(sistema):
    """Menú de consultas y reportes"""
    while True:
        sistema.limpiar_pantalla()
        print("\n" + "="*60)
        print("    CONSULTAS Y REPORTES".center(60))
        print("="*60)
        print("\n1. Estadísticas generales")
        print("2. Préstamos por usuario")
        print("3. Libros más prestados")
        print("4. Volver al menú principal")
        print("\n" + "-"*60)
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            total_libros = len(sistema.gestor_libros.listar_todos())
            libros_disponibles = len(sistema.gestor_libros.listar_disponibles())
            total_usuarios = len(sistema.gestor_usuarios.listar_todos())
            prestamos_activos = len(sistema.gestor_prestamos.listar_prestamos_activos())
            prestamos_vencidos = len(sistema.gestor_prestamos.listar_prestamos_vencidos())
            
            print("\n--- ESTADÍSTICAS GENERALES ---")
            print(f"\n  📚 Total de libros en catálogo: {total_libros}")
            print(f"  ✓ Libros disponibles: {libros_disponibles}")
            print(f"  👥 Usuarios registrados: {total_usuarios}")
            print(f"  📖 Préstamos activos: {prestamos_activos}")
            print(f"  ⚠ Préstamos vencidos: {prestamos_vencidos}")
            sistema.pausar()
        
        elif opcion == "2":
            id_usuario = int(input("\nIngrese ID del usuario: "))
            usuario = sistema.gestor_usuarios.buscar_por_id(id_usuario)
            
            if usuario:
                prestamos = sistema.gestor_prestamos.listar_prestamos_usuario(usuario)
                print(f"\n--- PRÉSTAMOS DE {usuario.nombre} ---")
                print(f"  Préstamos activos: {len(prestamos)}")
                for prestamo in prestamos:
                    print(f"\n  {prestamo}")
            else:
                print("\n✗ Usuario no encontrado")
            sistema.pausar()
        
        elif opcion == "3":
            print("\n--- LIBROS MÁS PRESTADOS ---")
            print("  (Funcionalidad en desarrollo)")
            sistema.pausar()
        
        elif opcion == "4":
            break

def menu_historial(sistema):
    """Menú de historial de operaciones"""
    sistema.limpiar_pantalla()
    print("\n" + "="*60)
    print("    HISTORIAL DE OPERACIONES".center(60))
    print("="*60)
    
    operaciones = sistema.historial.listar()
    if operaciones:
        print(f"\n  Últimas {len(operaciones)} operaciones:")
        for i, op in enumerate(operaciones[:20], 1):  # Mostrar solo las 20 más recientes
            print(f"\n  {i}. {op}")
    else:
        print("\n  No hay operaciones registradas")
    
    sistema.pausar()

def ejecutar_sistema():
    """Función principal que ejecuta el sistema"""
    sistema = SistemaBiblioteca()
    
    while True:
        sistema.limpiar_pantalla()
        mostrar_menu_principal()
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            menu_gestion_libros(sistema)
        elif opcion == "2":
            menu_gestion_usuarios(sistema)
        elif opcion == "3":
            menu_prestamos(sistema)
        elif opcion == "4":
            menu_consultas(sistema)
        elif opcion == "5":
            menu_historial(sistema)
        elif opcion == "6":
            print("\n¡Gracias por usar el Sistema de Gestión de Biblioteca!")
            print("="*60)
            break
        else:
            print("\n✗ Opción inválida. Intente nuevamente.")
            sistema.pausar()

# ==================== PUNTO DE ENTRADA ====================

if __name__ == "__main__":
    print("\n" + "="*60)
    print("  Iniciando Sistema de Gestión de Biblioteca...".center(60))
    print("="*60)
    input("\nPresione Enter para comenzar...")
    ejecutar_sistema()